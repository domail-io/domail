using System.Net.Http.Headers;
using System.Text;
using System.Text.Json;

namespace DomailExample;

public class Program
{
    public static async Task<int> Main(string[] args)
    {
        string? domailUrl = Environment.GetEnvironmentVariable("DOMAIL_URL");
        string? wsUsername = Environment.GetEnvironmentVariable("DOMAIL_WS_USERNAME");
        string? wsPassword = Environment.GetEnvironmentVariable("DOMAIL_WS_PASSWORD");

        if (string.IsNullOrWhiteSpace(domailUrl) || 
            string.IsNullOrWhiteSpace(wsUsername) || 
            string.IsNullOrWhiteSpace(wsPassword))
        {
            Console.Error.WriteLine("Error: DOMAIL_URL, DOMAIL_WS_USERNAME, and DOMAIL_WS_PASSWORD must be set.");
            return 1;
        }

        string recipient = args.Length > 0 ? args[0] : "recipient@example.com";
        string endpoint = $"{domailUrl.TrimEnd('/')}/ws/domail-input-rest/email/send";

        var payload = new
        {
            scenario = "Default_REST",
            subject = "Transactional Notice via .NET",
            htmlBody = "<h1>Hello from .NET 8</h1><p>Your subscription is active.</p>",
            to = new[]
            {
                new { addressName = "Valued Customer", emailAddress = recipient }
            }
        };

        using var client = new HttpClient();
        client.Timeout = TimeSpan.FromSeconds(15);

        string basicAuth = Convert.ToBase64String(Encoding.UTF8.GetBytes($"{wsUsername}:{wsPassword}"));
        client.DefaultRequestHeaders.Authorization = new AuthenticationHeaderValue("Basic", basicAuth);

        string json = JsonSerializer.Serialize(payload);
        using var content = new StringContent(json, Encoding.UTF8, "application/json");

        HttpResponseMessage response = await client.PostAsync(endpoint, content);
        string responseBody = await response.Content.ReadAsStringAsync();

        if (!response.IsSuccessStatusCode)
        {
            Console.Error.WriteLine($"HTTP Error {(int)response.StatusCode}: {responseBody}");
            return 1;
        }

        Console.WriteLine($"Communication dispatched successfully (HTTP {(int)response.StatusCode}): {responseBody}");
        return 0;
    }
}
