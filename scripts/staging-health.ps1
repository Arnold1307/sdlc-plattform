[CmdletBinding()]
param(
    [int]$TimeoutSeconds = 10
)

$ErrorActionPreference = 'Stop'
if (-not (Get-Command curl.exe -ErrorAction SilentlyContinue)) {
    throw 'curl.exe is required for the local staging health probe.'
}
$checks = @(
    @{ Name = 'SpecLab'; Url = 'http://localhost:8081/actuator/health' },
    @{ Name = 'ACTOR'; Url = 'http://localhost:8082/actuator/health' },
    @{ Name = 'OpenWiki'; Url = 'http://localhost:8083/healthz' }
)
$failed = [System.Collections.Generic.List[string]]::new()

foreach ($check in $checks) {
    try {
        $responseText = (& curl.exe --silent --show-error --max-time $TimeoutSeconds --write-out "`n%{http_code}" $check.Url) -join "`n"
        if ($LASTEXITCODE -ne 0) {
            $failed.Add("$($check.Name): request failed ($($check.Url))")
            continue
        }
        $responseParts = $responseText -split "`n", 2
        $bodyText = $responseParts[0]
        $statusCode = [int]$responseParts[1].Trim()
        if ($statusCode -ne 200) {
            $failed.Add("$($check.Name): HTTP $statusCode")
            continue
        }

        if ($check.Name -ne 'OpenWiki') {
            $body = $bodyText | ConvertFrom-Json
            if ($body.status -ne 'UP') {
                $failed.Add("$($check.Name): health status is '$($body.status)'")
                continue
            }
        }
        Write-Output "$($check.Name): healthy ($($check.Url))"
    }
    catch {
        $failed.Add("$($check.Name): request failed ($($check.Url))")
    }
}

if ($failed.Count -gt 0) {
    $failed | ForEach-Object { Write-Error $_ }
    exit 1
}

Write-Output 'Local staging health probe passed. This does not prove deploy, rollback, release-event delivery, or production readiness.'
