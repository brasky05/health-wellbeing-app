-- Health Parameters Table
CREATE TABLE IF NOT EXISTS health_parameters (
    id BIGSERIAL PRIMARY KEY,
    date DATE NOT NULL,
    blood_pressure_systolic INTEGER,
    blood_pressure_diastolic INTEGER,
    heart_rate INTEGER,
    weight DECIMAL(5,2),
    temperature DECIMAL(4,2),
    blood_sugar DECIMAL(5,2),
    notes TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Journal Entries Table
CREATE TABLE IF NOT EXISTS journal_entries (
    id BIGSERIAL PRIMARY KEY,
    date DATE NOT NULL,
    mood VARCHAR(50),
    energy_level INTEGER CHECK (energy_level >= 1 AND energy_level <= 10),
    sleep_hours DECIMAL(4,2),
    exercise_minutes INTEGER,
    stress_level INTEGER CHECK (stress_level >= 1 AND stress_level <= 10),
    journal_text TEXT,
    gratitude TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Create indexes for better query performance
CREATE INDEX IF NOT EXISTS idx_health_parameters_date ON health_parameters(date);
CREATE INDEX IF NOT EXISTS idx_journal_entries_date ON journal_entries(date);

-- ============================================================================
-- ROW LEVEL SECURITY (RLS) SETUP
-- ============================================================================
-- For DEVELOPMENT: RLS is DISABLED to avoid warnings and simplify setup
-- For PRODUCTION: Enable RLS and implement proper authentication policies
-- ============================================================================

-- OPTION 1: DISABLE RLS (Recommended for Development - No Warnings)
-- This is the simplest approach for development/testing
ALTER TABLE health_parameters DISABLE ROW LEVEL SECURITY;
ALTER TABLE journal_entries DISABLE ROW LEVEL SECURITY;

-- OPTION 2: ENABLE RLS WITH PERMISSIVE POLICIES (Alternative for Development)
-- Uncomment the lines below if you want to keep RLS enabled
-- Note: Supabase will show a warning about permissive policies, but this is expected for development
/*
ALTER TABLE health_parameters ENABLE ROW LEVEL SECURITY;
ALTER TABLE journal_entries ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Allow all operations on health_parameters" ON health_parameters
    FOR ALL USING (true) WITH CHECK (true);

CREATE POLICY "Allow all operations on journal_entries" ON journal_entries
    FOR ALL USING (true) WITH CHECK (true);
*/

-- OPTION 3: PRODUCTION-READY RLS (For when you add authentication)
-- Uncomment and modify when you're ready to implement user authentication
/*
ALTER TABLE health_parameters ENABLE ROW LEVEL SECURITY;
ALTER TABLE journal_entries ENABLE ROW LEVEL SECURITY;

-- Example: Allow users to only access their own data (requires auth.users table)
-- You'll need to add a user_id column to both tables first
CREATE POLICY "Users can view own health_parameters" ON health_parameters
    FOR SELECT USING (auth.uid() = user_id);

CREATE POLICY "Users can insert own health_parameters" ON health_parameters
    FOR INSERT WITH CHECK (auth.uid() = user_id);

CREATE POLICY "Users can update own health_parameters" ON health_parameters
    FOR UPDATE USING (auth.uid() = user_id);

CREATE POLICY "Users can delete own health_parameters" ON health_parameters
    FOR DELETE USING (auth.uid() = user_id);

-- Similar policies for journal_entries...
*/