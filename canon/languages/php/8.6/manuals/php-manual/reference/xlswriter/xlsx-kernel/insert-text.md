<!-- Source: PHP Documentation, php/doc-en, reference/xlswriter/xlsx-kernel/insert-text.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Vtiful\Kernel\Excel::insertText

Vtiful\Kernel\Excel insertText

# Description

    Vtiful\Kernel\Excel::insertText(int $row, int $column, int $data, [string $format])

Write text in a cell.

# Parameters

`row`  
cell row

`column`  
cell column

`data`  
data to be written

`format`  
String format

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

$file = $excel->fileName("free.xlsx")
    ->header(['name', 'money']);

for ($index = 0; $index < 10; $index++) {
    $file->insertText($index+1, 0, 'viest');
    $file->insertText($index+1, 1, 10000, '#,##0');
}

$file->output();

   
```

</div>
