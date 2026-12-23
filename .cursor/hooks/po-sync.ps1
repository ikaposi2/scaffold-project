# Fail open. Pull only. Never writes another project's board.
$ErrorActionPreference = "Stop"

function Write-Empty {
    [Console]::Out.Write("{}")
    exit 0
}

try {
    $null = [Console]::In.ReadToEnd()
    $root = (Get-Location).Path
    $peersPath = Join-Path $root "scrum\peers.json"
    $ackPath = Join-Path $root "scrum\po-sync-ack.json"
    if (-not (Test-Path $peersPath)) { Write-Empty }

    $peersDoc = Get-Content -Raw -Path $peersPath | ConvertFrom-Json
    $peers = @($peersDoc.peers)
    if ($peers.Count -eq 0) { Write-Empty }

    $ack = @{ peers = @{} }
    if (Test-Path $ackPath) {
        $ackDoc = Get-Content -Raw -Path $ackPath | ConvertFrom-Json
        if ($ackDoc.peers) {
            $ackDoc.peers.PSObject.Properties | ForEach-Object { $ack.peers[$_.Name] = $_.Value }
        }
    }

    $newer = @()
    foreach ($peer in $peers) {
        $slug = [string]$peer.slug
        $outbox = [string]$peer.outbox
        if (-not $slug -or -not $outbox) { continue }
        if (-not (Test-Path $outbox)) { continue }
        $packet = Get-Content -Raw -Path $outbox | ConvertFrom-Json
        $stamp = [string]$packet.updatedAt
        if (-not $stamp) { continue }
        $seen = [string]$ack.peers[$slug]
        if ($stamp -ne $seen) {
            $newer += $slug
        }
    }

    if ($newer.Count -eq 0) { Write-Empty }

    $names = ($newer -join ", ")
    $message = "Een peerpakket is nieuwer ($names). Draai de skill po-sync voordat de volgende story wordt gepakt. Wijzig het bord van het andere project niet."
    $payload = @{ followup_message = $message } | ConvertTo-Json -Compress
    [Console]::Out.Write($payload)
    exit 0
}
catch {
    Write-Empty
}
