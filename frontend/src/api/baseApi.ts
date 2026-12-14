import { createApi, fetchBaseQuery } from "@reduxjs/toolkit/query/react";

const API_URL = "http://127.0.0.1:8000/";

export const baseApi = createApi({
  reducerPath: "api",
  tagTypes: ["NumberPools"],
  baseQuery: fetchBaseQuery({
    baseUrl: API_URL,
  }),
  endpoints: () => ({}),
});
