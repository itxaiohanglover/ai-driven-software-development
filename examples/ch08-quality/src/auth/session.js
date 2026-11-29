const { randomUUID } = require('node:crypto');

let token = null;

function getToken() {
  return token;
}

// 教学替身：调用方仍可传入用户名和口令，但此模块不执行身份认证。
function login() {
  token = randomUUID();
  return token;
}

function logout() {
  token = null;
}

module.exports = { getToken, login, logout };
