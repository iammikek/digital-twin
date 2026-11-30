<!-- Source: PHP Documentation, php/doc-en, reference/xlswriter/xlsx-kernel/set-row.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Vtiful\Kernel\Excel::setRow

Vtiful\Kernel\Excel setRow

# Description

    Vtiful\Kernel\Excel::setRow(string $range, float $height, [resource $format])

Set the format of the row.

# Parameters

`range`  
cell start and end coordinate strings

`height`  
row height

`format`  
cell format resource

# Return Values

`Vtiful\Kernel\Excel` instance

# Examples

<div class="example">

<div class="title">

setRow example

</div>

```
<?php
$config = [
    'path' => './tests'
];

$excel = new \Vtiful\Kernel\Excel($config);
$excel->fileName('tutorial01.xlsx');

$format = new \Vtiful\Kernel\Format($excel->getHandle());
$boldStyle = $format->bold()->toResource();

$excel->header(['name', 'age'])
    ->data([['viest', 21]])
    ->setRow('A1', 20, $boldStyle)
    ->output();

   
```

</div>
