param([string]$Src = 'C:\Users\ttrog\Box\Classes\PDP711\Labs', [string]$Dest = 'C:\Github\lab-website\content\tutorials\tensorflow')
# Copies the PDP711 TensorFlow labs into page bundles and makes the website copies runnable by anyone:
# removes Google Drive mounting, adds a data download where needed, drops figures that no longer exist,
# and clears outputs from the in-class (exercise) versions. Originals are not touched.
Add-Type -AssemblyName System.Web.Extensions
$js = New-Object System.Web.Script.Serialization.JavaScriptSerializer
$js.MaxJsonLength = [int]::MaxValue
$js.RecursionLimit = 1000
$utf8 = New-Object System.Text.UTF8Encoding($false)

function Get-Src($cell) { ($cell['source'] | ForEach-Object { $_ }) -join '' }
function Set-Src($cell, [string]$text) {
  $lines = [regex]::Split($text, '(?<=\n)') | Where-Object { $_ -ne '' }
  $arr = New-Object 'System.Collections.Generic.List[string]'
  foreach ($l in $lines) { $arr.Add([string]$l) }
  $cell['source'] = $arr.ToArray()
}
function New-CodeCell([string]$text) {
  $c = [System.Collections.Generic.Dictionary[string,object]]::new()
  $c['cell_type'] = 'code'; $c['execution_count'] = $null
  $c['metadata'] = [System.Collections.Generic.Dictionary[string,object]]::new()
  $c['outputs'] = [object[]]::new(0)
  Set-Src $c $text; return ,$c
}

$download = @'
# Download the data file used in this notebook (skipped if it is already in your working folder)
import os, urllib.request
if not os.path.exists('rumpats.csv'):
    urllib.request.urlretrieve('https://kclabgroup.org/resources/tensorflow/feed-forward/rumpats.csv', 'rumpats.csv')
'@

function Get-DataUri([string]$f) { 'data:image/png;base64,' + [Convert]::ToBase64String([IO.File]::ReadAllBytes($f)) }
# Figures that were missing from the saved notebooks, kept in each bundle's figures/ folder and embedded in the web copies.
$figDir = @{ 'rumelhartnet_with_narrative.ipynb' = @('feed-forward\figures\concept_differentiation.png', 'feed-forward\figures\concept_diff_hclust.png') }
$diagram = 'continuous-recurrent\figures\speller_continuousSRN.png'

function Convert-Notebook([string]$from, [string]$to, [bool]$exercise, [bool]$needsData) {
  $figs = @($figDir[(Split-Path $from -Leaf)] | Where-Object { $_ })
  $fi = 0
  $nb = $js.DeserializeObject([IO.File]::ReadAllText($from, $utf8))
  $out = New-Object System.Collections.ArrayList
  $added = $false
  foreach ($cell in $nb['cells']) {
    $s = Get-Src $cell
    if ($cell['cell_type'] -eq 'code' -and ($s -match 'drive\.mount\(' -or $s -match '%cd /content/gdrive')) {
      if ($needsData -and -not $added) { [void]$out.Add((New-CodeCell $download).PSObject.BaseObject); $added = $true }
      continue
    }
    if ($cell['cell_type'] -eq 'markdown' -and $s -match '^Once the notebook has mounted the drive') { continue }
    if ($cell['cell_type'] -eq 'markdown') {
      $t = $s
      while ($t.Contains('![image.png](attachment:image.png)')) {
        $alt = if ($fi -eq 0) { 'MDS of the internal representations over training' } else { 'Hierarchical cluster plots of the internal representations over training' }
        $rep = if ($fi -lt $figs.Count) { "![$alt](" + (Get-DataUri (Join-Path $Dest $figs[$fi])) + ')' } else { '*(Figure not included in this version.)*' }
        $i = $t.IndexOf('![image.png](attachment:image.png)'); $t = $t.Substring(0, $i) + $rep + $t.Substring($i + 34); $fi++
      }
      $t = [regex]::Replace($t, "(?s)<div>\s*<br>\s*<img src='https://drive\.google\.com/[^>]*>\s*<div>\s*", { param($m) '<img src="' + (Get-DataUri (Join-Path $Dest $diagram)) + "`" width=`"250`" alt=`"The speller network: 20 word input units feed a recurrent hidden layer of 5 units, which feeds 9 letter output units`"/>`n`n" })
      $t = $t -replace '\s*\*\*Note\*\* the CONNECT library is still under development and not for public release\.', ''
      $t = $t -replace 'http://concepts\.psych\.wisc\.edu/index\.php/resources/quick-lens-tutorial-for-fully-recurrent-networks/', 'https://kclabgroup.org/resources/building-fully-recurrent-networks-in-lens/'
      if ($t -ne $s) { Set-Src $cell $t }
    }
    if ($exercise -and $cell['cell_type'] -eq 'code') { $cell['outputs'] = [object[]]::new(0); $cell['execution_count'] = $null }
    [void]$out.Add($cell)
  }
  if ($needsData -and -not $added) { $out.Insert(0, (New-CodeCell $download).PSObject.BaseObject) }
  $nb['cells'] = $out.ToArray()
  [IO.File]::WriteAllText($to, $js.Serialize($nb), $utf8)
  "{0} -> {1} cells" -f (Split-Path $to -Leaf), $out.Count
}

$plan = @(
  @{ dir = 'feed-forward'; main = 'FFLab\rumelhartnet_with_narrative.ipynb'; ex = 'FFLab\RumClass.ipynb'; data = $true;
     copy = @('FFLab\rumpats.csv', 'FFLab\NNTemplate.ipynb', 'FFLab\SavedModels\rumnet_trained_7k.h5') },
  @{ dir = 'simple-recurrent'; main = 'SRNLab\SRNLab.ipynb'; ex = 'SRNLab\SRN_in_class.ipynb'; data = $false; copy = @() },
  @{ dir = 'continuous-recurrent'; main = 'ContinuousLab\Continuous_demo_FULL.ipynb'; ex = 'ContinuousLab\Continuous_demo_skeleton.ipynb'; data = $false; copy = @() },
  @{ dir = 'dcnn'; main = 'DCNNLab\Building_a_DCNN.ipynb'; ex = 'DCNNLab\Building_a_DCNN_ForClass.ipynb'; data = $false; copy = @() }
)
foreach ($p in $plan) {
  $d = Join-Path $Dest $p.dir
  New-Item -ItemType Directory -Force $d | Out-Null
  Convert-Notebook (Join-Path $Src $p.main) (Join-Path $d (Split-Path $p.main -Leaf)) $false $p.data
  Convert-Notebook (Join-Path $Src $p.ex) (Join-Path $d (Split-Path $p.ex -Leaf)) $true $p.data
  foreach ($f in $p.copy) { Copy-Item (Join-Path $Src $f) $d -Force }
}
