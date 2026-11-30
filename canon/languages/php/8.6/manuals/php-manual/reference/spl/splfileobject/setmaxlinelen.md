<!-- Source: PHP Documentation, php/doc-en, reference/spl/splfileobject/setmaxlinelen.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SplFileObject::setMaxLineLen

Set maximum line length

# Description

    void SplFileObject::setMaxLineLen(int $maxLength)

Sets the maximum length of a line to be read.

# Parameters

`maxLength`  
The maximum length of a line.

# Return Values

# Errors/Exceptions

Throws `DomainException` when `maxLength` is less than zero.

# Examples

<div class="example">

<div class="title">

SplFileObject::setMaxLineLen example

</div>

```
<?php
$file = new SplFileObject("lipsum.txt");
$file->setMaxLineLen(20);
foreach ($file as $line) {
    echo $line . "\n";
}
?>

    
```

Contents of lipsum.txt

```
Lorem ipsum dolor sit amet, consectetur adipiscing elit.
Duis nec sapien felis, ac sodales nisl.
Nulla vitae magna vitae purus aliquet consequat.

    
```

    Lorem ipsum dolor s
    it amet, consectetu
    r adipiscing elit.

    Duis nec sapien fel
    is, ac sodales nisl
    .

    Nulla vitae magna v
    itae purus aliquet 
    consequat.

        

</div>

# See Also

SplFileObject::getMaxLineLen
