-- ============================================================
-- AutoForge AI — Supabase Database Schema
-- Run this in your Supabase SQL Editor to set up the projects table
-- Dashboard: https://supabase.com/dashboard → SQL Editor
-- ============================================================

-- Projects table: stores every AI analysis result
CREATE TABLE IF NOT EXISTS public.projects (
    id                   BIGSERIAL PRIMARY KEY,
    project_id           VARCHAR(16)   NOT NULL UNIQUE,
    description          TEXT          NOT NULL,
    budget               VARCHAR(20)   NOT NULL DEFAULT 'medium',
    timeline             VARCHAR(20)   NOT NULL DEFAULT 'normal',
    tech_stack           TEXT[]        DEFAULT '{}',
    estimated_cost       VARCHAR(50),
    timeline_weeks       INTEGER       DEFAULT 0,
    analysis             TEXT,
    proposal             TEXT,
    architecture_diagram TEXT,
    status               VARCHAR(20)   NOT NULL DEFAULT 'success',
    created_at           TIMESTAMPTZ   NOT NULL DEFAULT NOW(),
    updated_at           TIMESTAMPTZ   NOT NULL DEFAULT NOW()
);

-- Index for fast lookups
CREATE INDEX IF NOT EXISTS idx_projects_project_id  ON public.projects (project_id);
CREATE INDEX IF NOT EXISTS idx_projects_created_at  ON public.projects (created_at DESC);
CREATE INDEX IF NOT EXISTS idx_projects_status      ON public.projects (status);

-- Auto-update updated_at timestamp
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

DROP TRIGGER IF EXISTS set_updated_at ON public.projects;
CREATE TRIGGER set_updated_at
    BEFORE UPDATE ON public.projects
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

-- Enable Row Level Security (RLS) — important for production
ALTER TABLE public.projects ENABLE ROW LEVEL SECURITY;

-- Policy: allow all operations using the service/anon key (adjust for auth later)
CREATE POLICY "Allow all for now" ON public.projects
    FOR ALL USING (true) WITH CHECK (true);

-- ============================================================
-- Optional: Enable realtime updates for the dashboard
-- ============================================================
-- ALTER PUBLICATION supabase_realtime ADD TABLE public.projects;

-- ============================================================
-- Verify setup
-- ============================================================
SELECT 'AutoForge AI projects table created successfully!' AS status;
