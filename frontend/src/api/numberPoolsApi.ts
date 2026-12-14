import type { NumberPoolRequest, NumberPool } from "../types/numberPool";
import { baseApi } from "./baseApi";

const numberPoolApi = baseApi.injectEndpoints({
  endpoints: (build) => ({
    getNumberPools: build.query<NumberPool[], void>({
      query: () => "/number-pools",
      providesTags: ["NumberPools"],
    }),

    getNumberPool: build.query<NumberPool, number>({
      query: (poolId) => `/number-pools/${poolId}`,
      providesTags: ["NumberPools"],
    }),

    createNumberPool: build.mutation<NumberPool, NumberPoolRequest>({
      query: (payload) => ({
        url: "/number-pools",
        method: "POST",
        body: payload,
      }),
      invalidatesTags: ["NumberPools"],
    }),

    updateNumberPool: build.mutation<
      NumberPool,
      NumberPoolRequest & { pool_id: number }
    >({
      query: ({ pool_id, ...payload }) => ({
        url: `/number-pools/${pool_id}`,
        method: "PUT",
        body: payload,
      }),
      invalidatesTags: ["NumberPools"],
    }),

    deleteNumberPool: build.mutation<{ message: string }, number>({
      query: (pool_id) => ({
        url: `/number-pools/${pool_id}`,
        method: "DELETE",
      }),
      invalidatesTags: ["NumberPools"],
    }),
  }),
});

export const {
  useGetNumberPoolsQuery,
  useGetNumberPoolQuery,
  useCreateNumberPoolMutation,
  useUpdateNumberPoolMutation,
  useDeleteNumberPoolMutation,
} = numberPoolApi;
