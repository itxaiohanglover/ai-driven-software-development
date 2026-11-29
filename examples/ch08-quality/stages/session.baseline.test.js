const session = require('../../src/auth/session');

test('session should be refreshed after login', () => {
  const oldToken = session.getToken();
  session.login('user', 'pass');
  const newToken = session.getToken();
  expect(newToken).not.toBe(oldToken);
});

test('logout should clear the token', () => {
  session.login('user', 'pass');
  expect(session.getToken()).not.toBeNull();
  session.logout();
  expect(session.getToken()).toBeNull();
});
