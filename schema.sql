CREATE TABLE IF NOT EXISTS programs (
    program_code TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    season TEXT NOT NULL,
    status TEXT NOT NULL,
    eligibility TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS interests (
    interest_id TEXT PRIMARY KEY,
    student_name TEXT NOT NULL,
    email TEXT NOT NULL,
    program_code TEXT NOT NULL,
    status TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS change_requests (
    number INTEGER PRIMARY KEY AUTOINCREMENT,
    interest_id TEXT NOT NULL,
    new_value TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'waiting'
);

INSERT OR IGNORE INTO programs
(program_code, name, season, status, eligibility)
VALUES
('SWT', 'J-1 Summer Work Travel', 'Summer', 'Planning', 'University student eligibility is determined by the approved sponsor');

INSERT OR IGNORE INTO programs
(program_code, name, season, status, eligibility)
VALUES
('INT', 'International Internship', 'Year-round', 'Planning', 'Eligibility depends on the internship provider and program requirements');

INSERT OR IGNORE INTO programs
(program_code, name, season, status, eligibility)
VALUES
('UNI', 'University Application Support', 'Year-round', 'Active', 'Open to students seeking international university application guidance');

INSERT OR IGNORE INTO programs
(program_code, name, season, status, eligibility)
VALUES
('MAS', 'Masters Application Support', 'Year-round', 'Active', 'Open to applicants preparing for postgraduate university applications');

INSERT OR IGNORE INTO programs
(program_code, name, season, status, eligibility)
VALUES
('SAB', 'Study Abroad Guidance', 'Varies', 'Planning', 'Eligibility depends on the selected study abroad program');


INSERT OR IGNORE INTO interests
(interest_id, student_name, email, program_code, status)
VALUES
('I100', 'Jordan Ali', 'jordan@example.com', 'SWT', 'interest received');

INSERT OR IGNORE INTO interests
(interest_id, student_name, email, program_code, status)
VALUES
('I101', 'Maya Singh', 'maya@example.com', 'UNI', 'information sent');

INSERT OR IGNORE INTO interests
(interest_id, student_name, email, program_code, status)
VALUES
('I102', 'Aaron Joseph', 'aaron@example.com', 'INT', 'screening');

INSERT OR IGNORE INTO interests
(interest_id, student_name, email, program_code, status)
VALUES
('I103', 'Leah Mohammed', 'leah@example.com', 'MAS', 'follow-up needed');

INSERT OR IGNORE INTO interests
(interest_id, student_name, email, program_code, status)
VALUES
('I104', 'Daniel Roberts', 'daniel@example.com', 'SAB', 'interest received');