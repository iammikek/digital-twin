<!-- Source: PHP Documentation, php/doc-en, reference/xlswriter/xlsx-kernel/get-handle.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Vtiful\Kernel\Excel::getHandle

Vtiful\Kernel\Excel getHandle

# Description

    Vtiful\Kernel\Excel::getHandle()

Get the xlsx text resource handle.

# Parameters

# Return Values

Resource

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
    ->header(['name', 'age']);

$handle = $file->getHandle();
?>

   
```

</div>
