// import React from 'react'

import { Button, Table } from "antd";
import type { TableColumnsType } from "antd";
import { useGetNumberPoolsQuery } from "../api/numberPoolsApi";
import type { NumberPool } from "../types/numberPool";

const NumberPoolsList = () => {
  const { data, isLoading, isError } = useGetNumberPoolsQuery();

  if (isError) {
    return "Something went wrong";
  }
  if (isLoading) {
    return "Loading...";
  }

  const columns: TableColumnsType<NumberPool> = [
    { title: "ID", dataIndex: "pool_id", key: "pool_id" },
    { title: "Name", dataIndex: "name", key: "name" },
    { title: "Description", dataIndex: "description", key: "description" },
    { title: "Created When", dataIndex: "created_when", key: "created_when" },
  ];

  return (
    <div className="p-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-semibold">Number Pools</h1>
          <p>Manage youur numebr inventory groups</p>
        </div>
        <Button type="primary"> + Create Button</Button>

        <Table<NumberPool>
          columns={columns}
          dataSource={data ?? []}
          loading={isLoading}
          rowKey="pool_id"
          pagination={false}
        />
      </div>
    </div>
  );
};

export default NumberPoolsList;
