
import api from "./api";
import type {
  ResearchRequest,
  ResearchResponse,
} from "../types/research";

export async function runCompanyResearch(
  symbol: string
): Promise<ResearchResponse> {
  const request: ResearchRequest = {
    symbol: symbol.trim().toUpperCase(),
  };

  const response = await api.post<ResearchResponse>(
    "/api/research/",
    request
  );

  return response.data;
}
