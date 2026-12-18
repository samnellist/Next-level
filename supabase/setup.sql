-- Next Level: database setup.
-- Run once in Supabase: SQL Editor -> New query -> paste all of this -> Run.
-- Safe to run again: it only creates what is missing.

-- People who use the app (one row per account).
create table if not exists public.profiles (
  id uuid primary key references auth.users on delete cascade,
  email text,
  first_name text,
  last_name text,
  age int,
  weight numeric,
  plan text,
  sub_status text,
  trial_start date,
  created_at timestamptz not null default now(),
  last_seen_at timestamptz not null default now()
);

-- Everything a person saves in the app (matches, rounds, plans...), one row per key.
create table if not exists public.user_data (
  user_id uuid not null default auth.uid() references auth.users on delete cascade,
  key text not null check (length(key) between 1 and 200),
  value text not null,
  updated_at timestamptz not null default now(),
  primary key (user_id, key)
);

-- Accounts allowed to see the admin page and the help inbox.
create table if not exists public.admins (
  user_id uuid primary key references auth.users on delete cascade
);

-- Help inbox: each person's conversation with you.
create table if not exists public.help_messages (
  id bigint generated always as identity primary key,
  user_id uuid not null references auth.users on delete cascade,
  sender text not null check (sender in ('user', 'admin')),
  author_name text check (length(author_name) <= 100),
  body text not null check (length(body) between 1 and 2000),
  created_at timestamptz not null default now()
);
create index if not exists help_messages_user_idx on public.help_messages (user_id, created_at);

create or replace function public.is_admin()
returns boolean language sql stable security definer set search_path = '' as $$
  select exists (select 1 from public.admins where user_id = auth.uid());
$$;

alter table public.profiles enable row level security;
alter table public.user_data enable row level security;
alter table public.admins enable row level security;
alter table public.help_messages enable row level security;

drop policy if exists "own profile or admin can read" on public.profiles;
create policy "own profile or admin can read" on public.profiles
  for select to authenticated using (id = auth.uid() or public.is_admin());
drop policy if exists "create own profile" on public.profiles;
create policy "create own profile" on public.profiles
  for insert to authenticated with check (id = auth.uid());
drop policy if exists "update own profile" on public.profiles;
create policy "update own profile" on public.profiles
  for update to authenticated using (id = auth.uid()) with check (id = auth.uid());

drop policy if exists "own data only" on public.user_data;
create policy "own data only" on public.user_data
  for all to authenticated using (user_id = auth.uid()) with check (user_id = auth.uid());

drop policy if exists "see own admin row" on public.admins;
create policy "see own admin row" on public.admins
  for select to authenticated using (user_id = auth.uid());

drop policy if exists "read own messages or admin" on public.help_messages;
create policy "read own messages or admin" on public.help_messages
  for select to authenticated using (user_id = auth.uid() or public.is_admin());
drop policy if exists "send as yourself or reply as admin" on public.help_messages;
create policy "send as yourself or reply as admin" on public.help_messages
  for insert to authenticated with check (
    (sender = 'user' and user_id = auth.uid())
    or (sender = 'admin' and public.is_admin())
  );

-- Counts only, no names or emails: safe for Jarvis's Users worker to read.
create or replace function public.public_stats()
returns json language sql stable security definer set search_path = '' as $$
  select json_build_object(
    'users_total', (select count(*) from public.profiles),
    'new_7d', (select count(*) from public.profiles where created_at > now() - interval '7 days'),
    'active_today', (select count(*) from public.profiles where last_seen_at > now() - interval '1 day'),
    'active_7d', (select count(*) from public.profiles where last_seen_at > now() - interval '7 days'),
    'on_trial', (select count(*) from public.profiles where sub_status = 'trial'),
    'help_messages_7d', (select count(*) from public.help_messages where sender = 'user' and created_at > now() - interval '7 days')
  );
$$;
revoke all on function public.public_stats() from public;
grant execute on function public.public_stats() to anon, authenticated;
