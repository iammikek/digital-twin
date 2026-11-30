<!-- Source: PHP Documentation, php/doc-en, reference/reflection/reflectionconstant/getfilename.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ReflectionConstant::getFileName

Gets name of the defining file

# Description

    string ReflectionConstant::getFileName()

Gets the filename of the file in which the constant has been defined.

# Parameters

# Return Values

Returns the filename of the file in which the constant has been defined. If the constant is defined in the PHP core or in a PHP extension, `false` is returned.
