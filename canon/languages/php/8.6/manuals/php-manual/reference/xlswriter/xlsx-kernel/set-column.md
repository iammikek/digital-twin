<!-- Source: PHP Documentation, php/doc-en, reference/xlswriter/xlsx-kernel/set-column.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Vtiful\Kernel\Excel::setColumn

Vtiful\Kernel\Excel setColumn

# Description

    Vtiful\Kernel\Excel::setColumn(string $range, float $width, [resource $format])

Set the format of the column.

# Parameters

`range`  
cell start and end coordinate strings

`width`  
column width

`format`  
cell format resource

# Return Values

`Vtiful\Kernel\Excel` instance

# Examples

<div class="example">

<div class="title">

setColumn example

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
    ->setColumn('A:A', 200, $boldStyle)
    ->output();

   
```

</div>
