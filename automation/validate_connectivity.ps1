<#
.SYNOPSIS
    Validates hybrid DNS resolution and TCP reachability post-cutover or pre-flight.
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string[]]$Targets,

    [int]$TimeoutMs = 3000
)

$results = foreach ($entry in $Targets) {
    $parts = $entry -split ':'
    $hostName = $parts[0]
    $port = if ($parts.Count -gt 1) { [int]$parts[1] } else { 443 }

    $dnsOk = $false
    try {
        [System.Net.Dns]::GetHostAddresses($hostName) | Out-Null
        $dnsOk = $true
    } catch {
        $dnsOk = $false
    }

    $tcpClient = New-Object System.Net.Sockets.TcpClient
    $tcpOk = $false
    try {
        $async = $tcpClient.BeginConnect($hostName, $port, $null, $null)
        $wait = $async.AsyncWaitHandle.WaitOne($TimeoutMs, $false)
        if ($wait -and $tcpClient.Connected) {
            $tcpOk = $true
        }
    } catch {
        $tcpOk = $false
    } finally {
        $tcpClient.Close()
    }

    [PSCustomObject]@{
        Target       = $entry
        DnsResolved  = $dnsOk
        TcpReachable = $tcpOk
        Status       = if ($dnsOk -and $tcpOk) { 'PASS' } else { 'FAIL' }
    }
}

$results | Format-Table -AutoSize
if ($results.Status -contains 'FAIL') {
    exit 1
}
