<!-- Source: PHP Documentation, php/doc-en, reference/xlswriter/xlsx-format/italic.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Vtiful\Kernel\Format::italic

Vtiful\Kernel\Format italic

# Description

    Vtiful\Kernel\Format::italic(resource $handle)

`Vtiful\Kernel\Format` italic format

# Parameters

`handle`  
xlsx file handle

# Return Values

Resource

# Examples

<div class="example">

<div class="title">

Italic style example

</div>

```
<?php
$config = [
    'path' => './tests'
];

$excel = new \Vtiful\Kernel\Excel($config);
$excel->fileName('tutorial01.xlsx');

$format = new \Vtiful\Kernel\Format($excel->getHandle());
$italicStyle = $format->italic()->toResource();

$excel->header(['name', 'age'])
    ->data([['viest', 21]])
    ->setColumn('A:A', 200, $italicStyle)
    ->output();
?>

   
```

</div>
