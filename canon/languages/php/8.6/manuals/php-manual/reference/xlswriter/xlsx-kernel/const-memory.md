<!-- Source: PHP Documentation, php/doc-en, reference/xlswriter/xlsx-kernel/const-memory.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Vtiful\Kernel\Excel::constMemory

Vtiful\Kernel\Excel constMemory

# Description

    Vtiful\Kernel\Excel::constMemory(string $fileName, [string $sheetName])

Write a large file with constant memory usage.

# Parameters

`fileName`  
XLSX file name

`sheetName`  
Worksheet name

# Return Values

`Vtiful\Kernel\Excel` instance

# Examples

<div class="example">

<div class="title">

example

</div>

```
<?php
$config = [
  'path' => '/home/viest'
];

$fileObject = new \Vtiful\Kernel\Excel($config);

$file = $fileObject->constMemory('tutorial.xlsx', 'sheet');
?>

   
```

</div>
