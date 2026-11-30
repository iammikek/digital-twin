<!-- Source: PHP Documentation, php/doc-en, reference/xlswriter/xlsx-format/align.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Vtiful\Kernel\Format::align

Vtiful\Kernel\Format align

# Description

    Vtiful\Kernel\Format::align(resource $handle, int $style)

set cell align

# Parameters

`handle`  
xlsx file handle

`style`  
`Vtiful\Kernel\Format` constant

# Return Values

Resource

# Examples

<div class="example">

<div class="title">

Align style example

</div>

```
<?php
$config = [
    'path' => './tests'
];

$excel = new \Vtiful\Kernel\Excel($config);
$excel->fileName('tutorial01.xlsx');

$format = new \Vtiful\Kernel\Format($excel->getHandle());
$alignStyle = $format->align(\Vtiful\Kernel\Format::FORMAT_ALIGN_LEFT)->toResource();

$excel->header(['name', 'age'])
    ->data([['viest', 21]])
    ->setColumn('A:A', 200, $alignStyle)
    ->output();
?>

   
```

</div>
