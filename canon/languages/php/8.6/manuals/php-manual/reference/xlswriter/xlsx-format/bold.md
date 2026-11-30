<!-- Source: PHP Documentation, php/doc-en, reference/xlswriter/xlsx-format/bold.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Vtiful\Kernel\Format::bold

Vtiful\Kernel\Format bold

# Description

    Vtiful\Kernel\Format::bold(resource $handle)

`Vtiful\Kernel\Format` bold format

# Parameters

`handle`  
xlsx file handle

# Return Values

Resource

# Examples

<div class="example">

<div class="title">

Bold style example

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
?>

   
```

</div>
