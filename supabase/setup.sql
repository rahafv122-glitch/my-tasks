-- Run once in Supabase: Dashboard > SQL Editor > New query > paste > Run.
-- One row per account holding that person's tasks (as JSON). Only the owner can read or write it.
create table if not exists public.task_sync (
  user_id uuid primary key default auth.uid() references auth.users(id) on delete cascade,
  data jsonb not null default '{}'::jsonb,
  updated_at timestamptz not null default now()
);
alter table public.task_sync enable row level security;

drop policy if exists "own row: read" on public.task_sync;
drop policy if exists "own row: insert" on public.task_sync;
drop policy if exists "own row: update" on public.task_sync;
create policy "own row: read"   on public.task_sync for select to authenticated using (user_id = (select auth.uid()));
create policy "own row: insert" on public.task_sync for insert to authenticated with check (user_id = (select auth.uid()));
create policy "own row: update" on public.task_sync for update to authenticated using (user_id = (select auth.uid())) with check (user_id = (select auth.uid()));
grant select, insert, update on public.task_sync to authenticated;

-- Lets a signed-in person delete their own account (Apple requires in-app account deletion).
-- Deleting the auth user also deletes their task_sync row (on delete cascade).
create or replace function public.delete_my_account()
returns void
language sql
security definer
set search_path = ''
as $$
  delete from auth.users where id = auth.uid();
$$;
revoke all on function public.delete_my_account() from public, anon;
grant execute on function public.delete_my_account() to authenticated;
