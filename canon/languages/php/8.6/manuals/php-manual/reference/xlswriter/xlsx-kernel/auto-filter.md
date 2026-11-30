<!-- Source: PHP Documentation, php/doc-en, reference/xlswriter/xlsx-kernel/auto-filter.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Vtiful\Kernel\Excel::autoFilter

Vtiful\Kernel\Excel autoFilter

# Description

    Vtiful\Kernel\Excel::autoFilter(string $scope)

Add autofilter to a worksheet.

# Parameters

`scope`  
Cell start and end coordinate string.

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

$file = $fileObject->fileName('test.xlsx')
        ->header(['name', 'age'])
        ->data($data)
        ->autoFilter('A1:B11')  // auto filter
        ->output();
?>

   
```

</div>
