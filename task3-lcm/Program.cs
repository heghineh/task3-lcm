using System.Globalization;
using System.Numerics;
using Microsoft.Extensions.Primitives;

var builder = WebApplication.CreateBuilder(args);
var app = builder.Build();

app.MapGet("/heghineh_aghajanyan_gmail_com", (HttpRequest request) =>
{
    if (!TryParseNatural(request.Query["x"], out BigInteger x) ||
        !TryParseNatural(request.Query["y"], out BigInteger y))
    {
        return Results.Text("NaN", "text/plain");
    }

    BigInteger gcd = BigInteger.GreatestCommonDivisor(x, y);
    BigInteger lcm = (x / gcd) * y;

    return Results.Text(lcm.ToString(CultureInfo.InvariantCulture), "text/plain");
});

app.Run();

static bool TryParseNatural(StringValues values, out BigInteger number)
{
    number = BigInteger.Zero;

    // A natural number is a positive integer written using ASCII digits.
    // Reject missing, repeated, empty, decimal, signed and nonnumeric inputs.
    if (values.Count != 1 || values[0] is not string text || text.Length == 0)
    {
        return false;
    }

    foreach (char digit in text)
    {
        if (digit < '0' || digit > '9')
        {
            return false;
        }
    }

    return BigInteger.TryParse(text, NumberStyles.None,
        CultureInfo.InvariantCulture, out number) && number > BigInteger.Zero;
}
