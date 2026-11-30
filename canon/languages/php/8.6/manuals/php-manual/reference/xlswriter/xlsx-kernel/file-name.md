<!-- Source: PHP Documentation, php/doc-en, reference/xlswriter/xlsx-kernel/file-name.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Vtiful\Kernel\Excel::fileName

Vtiful\Kernel\Excel fileName

# Description

    Vtiful\Kernel\Excel::fileName(string $fileName, [string $sheetName])

Create a brand new xlsx file and create a worksheet.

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

$file = $fileObject->fileName('tutorial.xlsx', 'sheet');
?>

   
```

</div>
