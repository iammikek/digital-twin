<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlbreakiterator/getpartsiterator.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

IntlBreakIterator::getPartsIterator

Create iterator for navigating fragments between boundaries

# Description

    IntlPartsIterator IntlBreakIterator::getPartsIterator([int $type = IntlPartsIterator::KEY_SEQUENTIAL])

# Parameters

`type`  
Optional key type. Possible values are: `IntlPartsIterator::KEY_SEQUENTIAL` - The default. Sequentially increasing integers used as key., `IntlPartsIterator::KEY_LEFT` - Byte offset left of current part used as key., `IntlPartsIterator::KEY_RIGHT` - Byte offset right of current part used as key.

# Return Values
