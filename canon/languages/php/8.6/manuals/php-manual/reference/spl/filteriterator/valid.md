<!-- Source: PHP Documentation, php/doc-en, reference/spl/filteriterator/valid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

FilterIterator::valid

Check whether the current element is valid

# Description

    bool FilterIterator::valid()

Checks whether the current element is valid.

> [!NOTE]
> The standard implementation of this function will initially return `false` until the inner iterator is advanced to the first accepted element.

# Parameters

# Return Values

`true` if the current element is valid, otherwise `false`
