-- CREATE TABLE users (
-- id INTEGER PRIMARY KEY, 
-- name TEXT NOT NULL, 
-- username TEXT NOT NULL UNIQUE,
-- email TEXT, 
-- age INTEGER,
-- created_at DATETIME DEFAULT CURRENT_TIMESTAMP
-- );

--ALTER TABLE users ADD COLUMN status TEXT;

-- DROP TABLE users;

-- INSERT INTO users (name, username)
-- VALUES ('Anna Lin', 'anna123');

-- INSERT INTO users (name, username)
-- VALUES ('John Smith', 'js'), ('Sally Smith', 'ss'), ('Abby Abraham', 'aa');

-- WHERE username = 'js';
-- LIMIT 2;

-- UPDATE users SET email = 'newemail.gmail.com' WHERE id = 1;
-- SELECT * FROM users
-- WHERE username = 'js'

-- CREATE TABLE posts (
--     id INTEGER PRIMARY KEY,
--     user_id INTEGER REFERENCES user(id), --foreign key
--     title TEXT NOT NULL, 
--     body TEXT NOT NULL
-- );

-- INSERT INTO posts (user_id, title, body)
-- VALUES (4, 'my first post', 'My name is Abby...')
-- CREATE VIEW posts_info AS
--     SELECT p.body, u.username FROM posts p
--     JOIN users u ON p.user_id = u.id;

SELECT * FROM posts_info