# Task 3 — C# LCM web method

ASP.NET Core minimal HTTP GET API; no dependencies other than .NET 10.

Endpoint:
`/heghineh_aghajanyan_gmail_com?x=12&y=18`

The response body is exactly `36`, with media type `text/plain`. Invalid
or missing parameters produce exactly `NaN` with HTTP 200. This implementation
interprets natural numbers as positive integers (1, 2, 3, ...); leading zeros
are accepted. BigInteger prevents fixed-size integer overflow.

## Run locally

With the .NET 10 SDK:

```sh
dotnet run --urls http://localhost:5000
```

In another terminal:

```sh
python3 test_endpoint.py http://localhost:5000
```

Or using Docker:

```sh
docker build -t task3-lcm .
docker run --rm -p 10000:10000 task3-lcm
```

## Deploy to Render

1. Create a repository on GitHub; put the files in this folder at its root.
2. In https://dashboard.render.com, select New > Web Service.
3. Connect the GitHub repository, choose Docker as the language/runtime,
   and select the Free instance type. Set the service name to a unique name.
4. Deploy. Wait until the service is live and copy the actual onrender.com URL.
   The supplied Dockerfile listens on port 10000, Render's default web-service port.
5. Visit the deployed endpoint with `?x=12&y=18`; confirm that the body is
   exactly `36`. Run the included HTTP smoke tests against the live URL.
6. Wake the service before submitting by opening the test URL and waiting for
   the plain-text response.

Only after deployment and verification, substitute the actual host into:

```
!task3 heghineh.aghajanyan@gmail.com https://YOUR-SERVICE.onrender.com/heghineh_aghajanyan_gmail_com?x={}&y={}
```

Keep the two literal `{}` placeholders in the submission.
