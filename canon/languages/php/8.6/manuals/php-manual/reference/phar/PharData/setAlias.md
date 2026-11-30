<!-- Source: PHP Documentation, php/doc-en, reference/phar/PharData/setAlias.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

PharData::setAlias

Dummy function (Phar::setAlias is not valid for PharData)

# Description

    bool PharData::setAlias(string $alias)

Non-executable tar/zip archives cannot have an alias, so this method simply throws an exception.

# Parameters

`alias`  
A shorthand string that this archive can be referred to in `phar` stream wrapper access. This parameter is ignored.

# Return Values

# Errors/Exceptions

Throws `PharException` on all method calls

# See Also

`Phar::setAlias`
