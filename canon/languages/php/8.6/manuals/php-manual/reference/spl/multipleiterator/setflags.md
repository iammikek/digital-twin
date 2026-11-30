<!-- Source: PHP Documentation, php/doc-en, reference/spl/multipleiterator/setflags.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MultipleIterator::setFlags

Sets flags

# Description

    void MultipleIterator::setFlags(int $flags)

Replaces the flags that control how the attached iterators are iterated over.

As `MultipleIterator::MIT_NEED_ANY` and `MultipleIterator::MIT_KEYS_NUMERIC` are `0`, a flag that is not given falls back to them: for example, passing only `MultipleIterator::MIT_KEYS_ASSOC` also switches the iterator to `MultipleIterator::MIT_NEED_ANY`.

# Parameters

`flags`  
A bitmask of the [MultipleIterator constants](#multipleiterator.constants): `MultipleIterator::MIT_NEED_ALL` or `MultipleIterator::MIT_NEED_ANY`, combined with `MultipleIterator::MIT_KEYS_NUMERIC` or `MultipleIterator::MIT_KEYS_ASSOC`.

# Return Values

# See Also

Flag Constants

MultipleIterator::\_\_construct

MultipleIterator::getFlags
