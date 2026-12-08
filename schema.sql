CREATE TABLE IF NOT EXISTS applications (
    app_id TEXT PRIMARY KEY,
    student_name TEXT NOT NULL,
    email TEXT NOT NULL,
    program_code TEXT NOT NULL,
    intake_term TEXT NOT NULL,
    status TEXT NOT NULL,
    FOREIGN KEY (program_code) REFERENCES programs(program_code)
);

CREATE TABLE IF NOT EXISTS programs (
    program_code TEXT PRIMARY KEY,
    program_name TEXT NOT NULL,
    app_type TEXT NOT NULL,
    program_level TEXT NOT NULL,
    intake_term TEXT NOT NULL,
    status TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS change_requests (
    number INTEGER PRIMARY KEY AUTOINCREMENT,
    app_id TEXT NOT NULL,
    new_value TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'waiting'
);

INSERT OR IGNORE INTO programs
(program_code, program_name, app_type, program_level, intake_term, status)
VALUES
('SWT_129', 'Summer Work Travel Example', 'J-1', 'Work & Travel', 'Summer', 'Planning'),
('BAC_234', 'Howard University Example', 'F-1', 'Bachelor''s', 'Fall', 'Planning'),
('INT_498', 'Internship Example', 'Other', 'Internship', 'Summer', 'Planning'),
('MAS_021', 'Brown University Example', 'F-1', 'Master''s', 'Fall', 'Planning'),
('SAB_001', 'Study Abroad Example', 'Other', 'Study Abroad', 'Summer', 'Planning');

INSERT OR IGNORE INTO applications
(app_id, student_name, email, program_code, intake_term, status)
VALUES
('A100', 'Jordan Ali', 'jordan@example.com', 'SWT_129', 'Summer', 'application received'),
('A101', 'Maya Singh', 'maya@example.com', 'BAC_234', 'Fall', 'payment received'),
('A102', 'Aaron Joseph', 'aaron@example.com', 'INT_498', 'Summer', 'application received'),
('A103', 'Leah Mohammed', 'leah@example.com', 'MAS_021', 'Fall', 'visa in progress'),
('A104', 'Daniel Roberts', 'daniel@example.com', 'SAB_001', 'Summer', 'application received');