<#
.SYNOPSIS
    Summarizes recent Windows failed logon events.

.DESCRIPTION
    Reads Windows Security Event ID 4625 and groups failures by account name.
    Run in an authorized Windows lab or on a system you administer.

.EXAMPLE
    .\windows_failed_logons.ps1 -Hours 24
#>

param(
    [int]$Hours = 24
)

$startTime = (Get-Date).AddHours(-$Hours)

Write-Host "Reviewing failed logons since $startTime"

$events = Get-WinEvent -FilterHashtable @{
    LogName = "Security"
    Id = 4625
    StartTime = $startTime
} -ErrorAction SilentlyContinue

if (-not $events) {
    Write-Host "No failed logon events found."
    exit 0
}

$summary = foreach ($event in $events) {
    $xml = [xml]$event.ToXml()
    $data = @{}

    foreach ($item in $xml.Event.EventData.Data) {
        $data[$item.Name] = $item.'#text'
    }

    [pscustomobject]@{
        TimeCreated = $event.TimeCreated
        Account = $data["TargetUserName"]
        SourceIp = $data["IpAddress"]
        Workstation = $data["WorkstationName"]
        LogonType = $data["LogonType"]
        FailureReason = $data["FailureReason"]
    }
}

$summary |
    Group-Object Account |
    Sort-Object Count -Descending |
    Select-Object Count, Name |
    Format-Table -AutoSize

Write-Host ""
Write-Host "Triage questions:"
Write-Host "- Are failures concentrated against one account?"
Write-Host "- Are failures coming from one source IP or workstation?"
Write-Host "- Did any successful logon follow the failures?"
Write-Host "- Should the account be locked, reset, or escalated?"

