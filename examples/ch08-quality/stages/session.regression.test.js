const session = require('../../src/auth/session');

beforeEach(() => {
  session.logout();
  jest.spyOn(Date, 'now').mockReturnValue(1700000000000);
});

afterEach(() => {
  jest.restoreAllMocks();
});

test('login creates and saves a token', () => {
  const token = session.login('user', 'test-password');
  expect(typeof token).toBe('string');
  expect(token.length).toBeGreaterThan(0);
  expect(session.getToken()).toBe(token);
});

test('two logins at the same time issue different tokens', () => {
  const first = session.login('user', 'test-password');
  const second = session.login('user', 'test-password');
  expect(second).not.toBe(first);
});

test('token does not contain the submitted password', () => {
  const token = session.login('user', 'test-password');
  expect(token).not.toContain('test-password');
});

test('logout clears the token', () => {
  session.login('user', 'test-password');
  session.logout();
  expect(session.getToken()).toBeNull();
});

test('repeated logout keeps the session empty', () => {
  session.logout();
  session.logout();
  expect(session.getToken()).toBeNull();
});
