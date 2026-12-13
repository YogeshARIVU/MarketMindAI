
import api from "./api";

export interface EmailReportResponse {
  status: string;
  symbol: string;
  email: Record<string, unknown>;
}

export async function sendResearchReport(
  symbol: string,
  recipient: string
): Promise<EmailReportResponse> {
  const response = await api.post<EmailReportResponse>(
    "/api/reports/email",
    {
      symbol: symbol.trim().toUpperCase(),
      recipient: recipient.trim(),
    }
  );

  return response.data;
}
