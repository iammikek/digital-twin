<!-- Source: PHP Documentation, php/doc-en, reference/pdo/pdostatement/fetchobject.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

PDOStatement::fetchObject

Fetches the next row and returns it as an object

# Description

    object PDOStatement::fetchObject([string $class = "stdClass"], [array $constructorArgs = []])

Fetches the next row and returns it as an object. This function is an alternative to PDOStatement::fetch with `PDO::FETCH_CLASS` or `PDO::FETCH_OBJ` style.

When an object is fetched, its properties are assigned from respective column values, and afterwards its constructor is invoked.

# Parameters

`class`  
Name of the created class.

`constructorArgs`  
Elements of this array are passed to the constructor.

# Return Values

Returns an instance of the required class with property names that correspond to the column names .

# Errors/Exceptions

# See Also

PDOStatement::fetch
