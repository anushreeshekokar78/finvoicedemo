import API from "./api";

export const login = async (username: string, password: string) => {
  const res = await API.post("/token/", { username, password });
  localStorage.setItem("access", res.data.access);
  localStorage.setItem("refresh", res.data.refresh);
  return res.data;
};

export const register = async (username: string, password: string) => {
  const res = await API.post("/register/", { username, password });
  return res.data;
};
