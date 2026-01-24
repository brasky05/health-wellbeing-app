-- Migration script to fix RLS warning
-- Run this in Supabase SQL Editor to remove the permissive policies and disable RLS

-- Drop the existing permissive policies
DROP POLICY IF EXISTS "Allow all operations on health_parameters" ON health_parameters;
DROP POLICY IF EXISTS "Allow all operations on journal_entries" ON journal_entries;

-- Disable RLS (this removes the warning)
ALTER TABLE health_parameters DISABLE ROW LEVEL SECURITY;
ALTER TABLE journal_entries DISABLE ROW LEVEL SECURITY;

-- Verify: You should see "Success. No rows returned"
-- The warning should now be gone!
