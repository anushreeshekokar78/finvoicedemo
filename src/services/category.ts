import API from "./api";

export const getCategories = async () => {
  const res = await API.get("/categories/");
  return res.data;
};

export const addCategory = async (name: string, emoji: string) => {
  const res = await API.post("/categories/", { name, emoji });
  return res.data;
};
