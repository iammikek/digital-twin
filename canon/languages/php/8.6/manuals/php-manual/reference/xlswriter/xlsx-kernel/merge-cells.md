<!-- Source: PHP Documentation, php/doc-en, reference/xlswriter/xlsx-kernel/merge-cells.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Vtiful\Kernel\Excel::mergeCells

Vtiful\Kernel\Excel mergeCells

# Description

    Vtiful\Kernel\Excel::mergeCells(string $scope, string $data)

Merge Cells.

# Parameters

`scope`  
cell start and end coordinate strings

`data`  
string data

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

$excel = new \Vtiful\Kernel\Excel($config);

$excel->fileName("test.xlsx")
        ->mergeCells('A1:C1', 'Merge cells')
        ->output();

   
```

</div>
