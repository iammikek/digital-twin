<!-- Source: PHP Documentation, php/doc-en, reference/xlswriter/xlsx-kernel/output.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Vtiful\Kernel\Excel::output

Vtiful\Kernel\Excel output

# Description

    Vtiful\Kernel\Excel::output()

Output xlsx file to disk.

# Parameters

# Return Values

XLSX file path;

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
    
$path = $file->output();
?>

   
```

</div>
