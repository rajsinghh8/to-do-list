INSERT INTO users (id, name, email, password_hash, created_at)
VALUES ('11111111-1111-1111-1111-111111111111', 'Alice Johnson', 'alice@example.com', '$2b$10$QmXTQIA90VIz14em4e9e1ODt06KR4n/gTzVoaRqtmIZTK8AmtH43e', NOW()),
       ('22222222-2222-2222-2222-222222222222', 'Bob Smith', 'bob@example.com', '$2b$10$QmXTQIA90VIz14em4e9e1ODt06KR4n/gTzVoaRqtmIZTK8AmtH43e', NOW()),
       ('33333333-3333-3333-3333-333333333333', 'Cara Doe', 'cara@example.com', '$2b$10$QmXTQIA90VIz14em4e9e1ODt06KR4n/gTzVoaRqtmIZTK8AmtH43e', NOW())
ON CONFLICT (id) DO NOTHING;

INSERT INTO todos (id, title, description, status, priority, due_date, created_at, updated_at, completed_at, user_id, is_deleted)
VALUES ('aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaa1', 'Buy groceries', 'Milk, eggs, bread', 'PENDING', 'HIGH', CURRENT_DATE + 2, NOW(), NOW(), NULL, '11111111-1111-1111-1111-111111111111', false),
       ('aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaa2', 'Finish report', 'Quarterly sales report', 'IN_PROGRESS', 'MEDIUM', CURRENT_DATE + 5, NOW(), NOW(), NULL, '11111111-1111-1111-1111-111111111111', false),
       ('bbbbbbbb-bbbb-bbbb-bbbb-bbbbbbbbbbb1', 'Book flight', 'Trip to NYC', 'PENDING', 'LOW', CURRENT_DATE + 10, NOW(), NOW(), NULL, '22222222-2222-2222-2222-222222222222', false),
       ('cccccccc-cccc-cccc-cccc-ccccccccccc1', 'Plan workout', 'Weekly training plan', 'COMPLETED', 'MEDIUM', CURRENT_DATE + 1, NOW(), NOW(), NOW(), '33333333-3333-3333-3333-333333333333', false),
       ('cccccccc-cccc-cccc-cccc-ccccccccccc2', 'Pay bills', 'Utilities and rent', 'PENDING', 'HIGH', CURRENT_DATE + 3, NOW(), NOW(), NULL, '33333333-3333-3333-3333-333333333333', false)
ON CONFLICT (id) DO NOTHING;
