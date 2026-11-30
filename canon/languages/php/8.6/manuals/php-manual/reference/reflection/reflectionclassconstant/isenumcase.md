<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionclassconstant/isenumcase.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionClassConstant::isEnumCase

Checks if class constant is an Enum case

# Description

    bool ReflectionClassConstant::isEnumCase()

Checks if the class constant is an [Enum](#language.enumerations) case.

# Parameters

# Return Values

`true` if the class constant is an Enum case; `false` otherwise.

# Examples

<div id="reflectionclassconstant.isenumcase.example.basic" class="example">

<div class="title">

ReflectionClassConstant::isEnumCase example

</div>

Distinguish between Enum cases and regular class constants.

```
<?php
enum Status
{
    const BORING_CONSTANT = 'test';
    const ENUM_VALUE = Status::PUBLISHED;

    case DRAFT;
    case PUBLISHED;
    case ARCHIVED;
}

$reflection = new ReflectionEnum(Status::class);
foreach ($reflection->getReflectionConstants() as $constant) {
    echo "{$constant->name} is ",
        $constant->isEnumCase() ? "an enum case" : "a regular class constant",
        PHP_EOL;
}
?>

   
```

    BORING_CONSTANT is a regular class constant
    ENUM_VALUE is a regular class constant
    DRAFT is an enum case
    PUBLISHED is an enum case
    ARCHIVED is an enum case

       

</div>

# See Also

ReflectionEnum
