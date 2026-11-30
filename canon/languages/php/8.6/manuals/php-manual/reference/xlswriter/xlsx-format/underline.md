<!-- Source: PHP Documentation, php/doc-en, reference/xlswriter/xlsx-format/underline.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Vtiful\Kernel\Format::underline

Vtiful\Kernel\Format underline

# Description

    Vtiful\Kernel\Format::underline(resource $handle, int $style)

`Vtiful\Kernel\Format` underline format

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

Underline style example

</div>

```
<?php
$config = [
    'path' => './tests'
];

$excel = new \Vtiful\Kernel\Excel($config);
$excel->fileName('tutorial01.xlsx');

$format = new \Vtiful\Kernel\Format($excel->getHandle());
$underlineStyle = $format->underline(\Vtiful\Kernel\Format::UNDERLINE_SINGLE)->toResource();

$excel->header(['name', 'age'])
    ->data([['viest', 21]])
    ->setColumn('A:A', 200, $underlineStyle)
    ->output();
?>

   
```

</div>
