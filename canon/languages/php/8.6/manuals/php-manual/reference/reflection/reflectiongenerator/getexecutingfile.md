<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectiongenerator/getexecutingfile.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionGenerator::getExecutingFile

Gets the file name of the currently executing generator

# Description

    string ReflectionGenerator::getExecutingFile()

Get the full path and file name of the currently executing generator.

# Parameters

# Return Values

Returns the full path and file name of the currently executing generator.

# Examples

<div class="example">

<div class="title">

ReflectionGenerator::getExecutingFile example

</div>

```
<?php

class GenExample
{
    public function gen()
    {
        yield 1;
    }
}

$gen = (new GenExample)->gen();

$reflectionGen = new ReflectionGenerator($gen);

echo "File: {$reflectionGen->getExecutingFile()}";

    
```

    File: /path/to/file/example.php

        

</div>

# See Also

ReflectionGenerator::getExecutingLine, ReflectionGenerator::getExecutingGenerator
