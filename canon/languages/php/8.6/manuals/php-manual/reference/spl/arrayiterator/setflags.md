<!-- Source: PHP Documentation, php/doc-en, reference/spl/arrayiterator/setflags.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ArrayIterator::setFlags

Set behaviour flags

# Description

    void ArrayIterator::setFlags(int $flags)

Set the flags that change the behavior of the ArrayIterator.

# Parameters

`flags`  
The new ArrayIterator behavior. It takes on either a bitmask, or named constants. Using named constants is strongly encouraged to ensure compatibility for future versions.

The available behavior flags are listed below. The actual meanings of these flags are described in the [predefined constants](#arrayiterator.constants).

| value | constant |
|----|----|
| 1 | [ArrayIterator::STD_PROP_LIST](#arrayiterator.constants.std-prop-list) |
| 2 | [ArrayIterator::ARRAY_AS_PROPS](#arrayiterator.constants.array-as-props) |

ArrayIterator behavior flags

# Return Values

# Changelog

| Version | Description                      |
|---------|----------------------------------|
| 8.6.0   | This method has been deprecated. |

# See Also

ArrayIterator::getFlags
