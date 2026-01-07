PRAGMA foreign_keys = ON;

-- ORGANIZATION
CREATE TABLE organizations (
    org_id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    domain TEXT UNIQUE,
    created_at TIMESTAMP
);

-- TEAMS
CREATE TABLE teams (
    team_id TEXT PRIMARY KEY,
    org_id TEXT REFERENCES organizations(org_id),
    name TEXT,
    function TEXT,
    created_at TIMESTAMP
);

-- USERS
CREATE TABLE users (
    user_id TEXT PRIMARY KEY,
    org_id TEXT REFERENCES organizations(org_id),
    full_name TEXT,
    email TEXT UNIQUE,
    role TEXT,
    created_at TIMESTAMP
);

-- TEAM MEMBERSHIPS
CREATE TABLE team_memberships (
    team_id TEXT REFERENCES teams(team_id),
    user_id TEXT REFERENCES users(user_id),
    PRIMARY KEY (team_id, user_id)
);

-- PROJECTS
CREATE TABLE projects (
    project_id TEXT PRIMARY KEY,
    team_id TEXT REFERENCES teams(team_id),
    name TEXT,
    project_type TEXT,
    start_date DATE,
    end_date DATE
);

-- SECTIONS
CREATE TABLE sections (
    section_id TEXT PRIMARY KEY,
    project_id TEXT REFERENCES projects(project_id),
    name TEXT,
    position INTEGER
);

-- TASKS (parent + subtask via parent_task_id)
CREATE TABLE tasks (
    task_id TEXT PRIMARY KEY,
    project_id TEXT REFERENCES projects(project_id),
    section_id TEXT REFERENCES sections(section_id),
    parent_task_id TEXT REFERENCES tasks(task_id),
    name TEXT,
    description TEXT,
    assignee_id TEXT REFERENCES users(user_id),
    due_date DATE,
    completed BOOLEAN,
    created_at TIMESTAMP,
    completed_at TIMESTAMP
);

-- COMMENTS / STORIES
CREATE TABLE comments (
    comment_id TEXT PRIMARY KEY,
    task_id TEXT REFERENCES tasks(task_id),
    user_id TEXT REFERENCES users(user_id),
    body TEXT,
    created_at TIMESTAMP
);

-- CUSTOM FIELD DEFINITIONS
CREATE TABLE custom_fields (
    field_id TEXT PRIMARY KEY,
    org_id TEXT REFERENCES organizations(org_id),
    name TEXT,
    field_type TEXT
);

-- CUSTOM FIELD VALUES
CREATE TABLE custom_field_values (
    task_id TEXT REFERENCES tasks(task_id),
    field_id TEXT REFERENCES custom_fields(field_id),
    value TEXT,
    PRIMARY KEY (task_id, field_id)
);

-- TAGS
CREATE TABLE tags (
    tag_id TEXT PRIMARY KEY,
    name TEXT
);

-- TASK ↔ TAG
CREATE TABLE task_tags (
    task_id TEXT REFERENCES tasks(task_id),
    tag_id TEXT REFERENCES tags(tag_id),
    PRIMARY KEY (task_id, tag_id)
);
