<!-- Source: PHP Documentation, php/doc-en, reference/xlswriter/xlsx-kernel/insert-image.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Vtiful\Kernel\Excel::insertImage

Vtiful\Kernel\Excel insertImage

# Description

    Vtiful\Kernel\Excel::insertImage(int $row, int $column, string $localImagePath)

Insert a local image into the cell.

# Parameters

`row`  
cell row

`column`  
cell column

`localImagePath`  
local image path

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

$file = $excel->fileName("free.xlsx");

$file->insertImage(5, 0, '/vagrant/ASW-G-66.jpg');

$file->output();

   
```

</div>
