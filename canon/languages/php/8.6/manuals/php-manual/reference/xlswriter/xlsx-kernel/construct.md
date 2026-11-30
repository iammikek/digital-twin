<!-- Source: PHP Documentation, php/doc-en, reference/xlswriter/xlsx-kernel/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Vtiful\Kernel\Excel::\_\_construct

Vtiful\Kernel\Excel constructor

# Description

public

Vtiful\Kernel\Excel::\_\_construct

array

config

`Vtiful\Kernel\Excel` constructor, create a class object.

# Parameters

`config`  
XLSX file export configuration

# Examples

<div class="example">

<div class="title">

example

</div>

```
<?php
$config = [
  'path' => '/home/viest'
];

$excelObject = new \Vtiful\Kernel\Excel($config);
?>

   
```

</div>
