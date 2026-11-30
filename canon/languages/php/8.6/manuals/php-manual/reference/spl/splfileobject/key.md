<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileobject/key.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFileObject::key

Get line number

# Description

    int SplFileObject::key()

Gets the current line number.

> [!NOTE]
> This number may not reflect the actual line number in the file if SplFileObject::setMaxLineLen is used to read fixed lengths of the file.

# Parameters

# Return Values

Returns the current line number.

# Examples

<div class="example">

<div class="title">

SplFileObject::key example

</div>

```
<?php
$file = new SplFileObject("lipsum.txt");
foreach ($file as $line) {
    echo $file->key() . ". " . $line;
}
?>

    
```

    0. Lorem ipsum dolor sit amet, consectetur adipiscing elit. 
    1. Duis nec sapien felis, ac sodales nisl. 
    2. Lorem ipsum dolor sit amet, consectetur adipiscing elit.

        

</div>

<div class="example">

<div class="title">

SplFileObject::key example with SplFileObject::setMaxLineLen

</div>

```
<?php
$file = new SplFileObject("lipsum.txt");
$file->setMaxLineLen(20);
foreach ($file as $line) {
    echo $file->key() . ". " . $line . "\n";
}
?>

    
```

    0. Lorem ipsum dolor s
    1. it amet, consectetu
    2. r adipiscing elit. 
    3. 

    4. Duis nec sapien fel
    5. is, ac sodales nisl
    6. . 

    7. Lorem ipsum dolor s
    8. it amet, consectetu
    9. r adipiscing elit.


        

</div>

# See Also

SplFileObject::current, SplFileObject::seek, SplFileObject::next, SplFileObject::rewind, SplFileObject::valid
