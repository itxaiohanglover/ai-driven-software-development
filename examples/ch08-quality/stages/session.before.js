let token = null;

function getToken() {
  return token;
}

function login(username, password) {
  token = `${username}-${password}-${Date.now()}`;
  return token;
}

function logout() {
  token = null;
}

module.exports = {
  getToken,
  login,
  logout,
};
