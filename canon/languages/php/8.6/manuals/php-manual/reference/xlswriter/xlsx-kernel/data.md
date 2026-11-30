<!-- Source: PHP Documentation, php/doc-en, reference/xlswriter/xlsx-kernel/data.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Vtiful\Kernel\Excel::data

Vtiful\Kernel\Excel data

# Description

    Vtiful\Kernel\Excel::data(array $data)

Write a data in the worksheet.

# Parameters

`data`  
worksheet data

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
    ->header(['name', 'age'])
    ->data([
      ['viest', 23],
      ['wjx', 23],
    ]);
?>

   
```

</div>
