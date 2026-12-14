export interface NumberPool {
  pool_id: number;
  name: string;
  description: string | null;
  created_when: string;
}

export interface NumberPoolRequest {
  name: string;
  description: string | null;
}
