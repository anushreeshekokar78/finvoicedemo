import API from "./api";

export const getTransactions = async () => {
  const res = await API.get("/transactions/");
  return res.data;
};

export const addTransaction = async (amount: number, categoryId: number, type: string) => {
  const res = await API.post("/transactions/", {
    amount,
    category: categoryId,
    type,
  });
  return res.data;
};
