param([Parameter(Mandatory=$true)][string]$Checkout, [switch]$Check)
$arguments = @((Join-Path $PSScriptRoot "install.py"), $Checkout)
if ($Check) { $arguments += "--check" }
python @arguments
exit $LASTEXITCODE
