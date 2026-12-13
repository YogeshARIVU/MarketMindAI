
export interface ResearchRequest {
  symbol: string;
}

export interface AgentResult {
  [key: string]: unknown;
}

export interface ResearchResponse {
  symbol: string;
  company_name: string | null;
  total_agents: number;
  successful_agents: number;
  insufficient_data_agents: number;
  failed_agents: number;
  research_outlook: string;
  agent_results: AgentResult[];
  data_source: Record<string, unknown>;
  warnings: string[];
}
