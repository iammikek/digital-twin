<!-- Source: PHP Documentation, php/doc-en, reference/xlswriter/xlsx-kernel/header.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Vtiful\Kernel\Excel::header

Vtiful\Kernel\Excel header

# Description

    Vtiful\Kernel\Excel::header(array $headerData)

Write a header in the worksheet.

# Parameters

`headerData`  
worksheet header data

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
    'path' => './tests'
];

$fileObject  = new \Vtiful\Kernel\Excel($config);

$file = $fileObject->fileName('tutorial.xlsx', 'sheet_one')
    ->header(['name', 'age']);
?>

   
```

</div>
