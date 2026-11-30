<!-- Source: PHP Documentation, php/doc-en, reference/intl/intlchar.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

`IntlChar` provides access to a number of utility methods that can be used to access information about Unicode characters.

</div>

<div data-wrapper="1" role="class">

The methods and constants adhere closely to the names and behavior used by the underlying ICU library.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

IntlChar

</div>

<div role="class" data-wrapper="1" role="comment">

Constants

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

IntlChar::UNICODE_VERSION

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CODEPOINT_MIN

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CODEPOINT_MAX

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

float

</div>

<div data-wrapper="1" role="class">

IntlChar::NO_NUMERIC_VALUE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_ALPHABETIC

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_BINARY_START

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_ASCII_HEX_DIGIT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_BIDI_CONTROL

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_BIDI_MIRRORED

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_DASH

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_DEFAULT_IGNORABLE_CODE_POINT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_DEPRECATED

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_DIACRITIC

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_EXTENDER

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_FULL_COMPOSITION_EXCLUSION

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_GRAPHEME_BASE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_GRAPHEME_EXTEND

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_GRAPHEME_LINK

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_HEX_DIGIT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_HYPHEN

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_ID_CONTINUE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_ID_START

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_IDEOGRAPHIC

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_IDS_BINARY_OPERATOR

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_IDS_TRINARY_OPERATOR

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_IDS_UNARY_OPERATOR

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_ID_COMPAT_MATH_START

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_ID_COMPAT_MATH_CONTINUE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_JOIN_CONTROL

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_LOGICAL_ORDER_EXCEPTION

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_LOWERCASE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_MATH

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_NONCHARACTER_CODE_POINT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_QUOTATION_MARK

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_RADICAL

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_SOFT_DOTTED

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_TERMINAL_PUNCTUATION

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_UNIFIED_IDEOGRAPH

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_UPPERCASE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_WHITE_SPACE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_XID_CONTINUE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_XID_START

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_CASE_SENSITIVE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_S_TERM

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_VARIATION_SELECTOR

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_NFD_INERT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_NFKD_INERT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_NFC_INERT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_NFKC_INERT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_SEGMENT_STARTER

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_PATTERN_SYNTAX

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_PATTERN_WHITE_SPACE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_POSIX_ALNUM

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_POSIX_BLANK

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_POSIX_GRAPH

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_POSIX_PRINT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_POSIX_XDIGIT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_CASED

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_CASE_IGNORABLE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_CHANGES_WHEN_LOWERCASED

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_CHANGES_WHEN_UPPERCASED

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_CHANGES_WHEN_TITLECASED

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_CHANGES_WHEN_CASEFOLDED

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_CHANGES_WHEN_CASEMAPPED

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_CHANGES_WHEN_NFKC_CASEFOLDED

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_BINARY_LIMIT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_BIDI_CLASS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_INT_START

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_BLOCK

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_CANONICAL_COMBINING_CLASS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_DECOMPOSITION_TYPE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_EAST_ASIAN_WIDTH

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_GENERAL_CATEGORY

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_JOINING_GROUP

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_JOINING_TYPE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_LINE_BREAK

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_NUMERIC_TYPE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_SCRIPT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_HANGUL_SYLLABLE_TYPE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_NFD_QUICK_CHECK

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_NFKD_QUICK_CHECK

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_NFC_QUICK_CHECK

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_NFKC_QUICK_CHECK

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_LEAD_CANONICAL_COMBINING_CLASS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_TRAIL_CANONICAL_COMBINING_CLASS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_GRAPHEME_CLUSTER_BREAK

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_SENTENCE_BREAK

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_WORD_BREAK

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_BIDI_PAIRED_BRACKET_TYPE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_INT_LIMIT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_GENERAL_CATEGORY_MASK

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_MASK_START

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_MASK_LIMIT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_NUMERIC_VALUE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_DOUBLE_START

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_DOUBLE_LIMIT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_AGE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_STRING_START

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_BIDI_MIRRORING_GLYPH

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_CASE_FOLDING

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_ISO_COMMENT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_LOWERCASE_MAPPING

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_NAME

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_SIMPLE_CASE_FOLDING

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_SIMPLE_LOWERCASE_MAPPING

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_SIMPLE_TITLECASE_MAPPING

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_SIMPLE_UPPERCASE_MAPPING

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_TITLECASE_MAPPING

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_UNICODE_1_NAME

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_UPPERCASE_MAPPING

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_BIDI_PAIRED_BRACKET

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_STRING_LIMIT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_SCRIPT_EXTENSIONS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_OTHER_PROPERTY_START

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_OTHER_PROPERTY_LIMIT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_INVALID_CODE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_CATEGORY_UNASSIGNED

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_CATEGORY_GENERAL_OTHER_TYPES

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_CATEGORY_UPPERCASE_LETTER

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_CATEGORY_LOWERCASE_LETTER

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_CATEGORY_TITLECASE_LETTER

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_CATEGORY_MODIFIER_LETTER

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_CATEGORY_OTHER_LETTER

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_CATEGORY_NON_SPACING_MARK

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_CATEGORY_ENCLOSING_MARK

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_CATEGORY_COMBINING_SPACING_MARK

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_CATEGORY_DECIMAL_DIGIT_NUMBER

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_CATEGORY_LETTER_NUMBER

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_CATEGORY_OTHER_NUMBER

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_CATEGORY_SPACE_SEPARATOR

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_CATEGORY_LINE_SEPARATOR

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_CATEGORY_PARAGRAPH_SEPARATOR

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_CATEGORY_CONTROL_CHAR

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_CATEGORY_FORMAT_CHAR

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_CATEGORY_PRIVATE_USE_CHAR

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_CATEGORY_SURROGATE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_CATEGORY_DASH_PUNCTUATION

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_CATEGORY_START_PUNCTUATION

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_CATEGORY_END_PUNCTUATION

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_CATEGORY_CONNECTOR_PUNCTUATION

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_CATEGORY_OTHER_PUNCTUATION

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_CATEGORY_MATH_SYMBOL

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_CATEGORY_CURRENCY_SYMBOL

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_CATEGORY_MODIFIER_SYMBOL

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_CATEGORY_OTHER_SYMBOL

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_CATEGORY_INITIAL_PUNCTUATION

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_CATEGORY_FINAL_PUNCTUATION

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_CATEGORY_CHAR_CATEGORY_COUNT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_DIRECTION_LEFT_TO_RIGHT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_DIRECTION_RIGHT_TO_LEFT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_DIRECTION_EUROPEAN_NUMBER

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_DIRECTION_EUROPEAN_NUMBER_SEPARATOR

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_DIRECTION_EUROPEAN_NUMBER_TERMINATOR

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_DIRECTION_ARABIC_NUMBER

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_DIRECTION_COMMON_NUMBER_SEPARATOR

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_DIRECTION_BLOCK_SEPARATOR

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_DIRECTION_SEGMENT_SEPARATOR

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_DIRECTION_WHITE_SPACE_NEUTRAL

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_DIRECTION_OTHER_NEUTRAL

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_DIRECTION_LEFT_TO_RIGHT_EMBEDDING

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_DIRECTION_LEFT_TO_RIGHT_OVERRIDE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_DIRECTION_RIGHT_TO_LEFT_ARABIC

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_DIRECTION_RIGHT_TO_LEFT_EMBEDDING

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_DIRECTION_RIGHT_TO_LEFT_OVERRIDE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_DIRECTION_POP_DIRECTIONAL_FORMAT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_DIRECTION_DIR_NON_SPACING_MARK

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_DIRECTION_BOUNDARY_NEUTRAL

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_DIRECTION_FIRST_STRONG_ISOLATE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_DIRECTION_LEFT_TO_RIGHT_ISOLATE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_DIRECTION_RIGHT_TO_LEFT_ISOLATE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_DIRECTION_POP_DIRECTIONAL_ISOLATE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_DIRECTION_CHAR_DIRECTION_COUNT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_NO_BLOCK

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_BASIC_LATIN

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_LATIN_1_SUPPLEMENT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_LATIN_EXTENDED_A

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_LATIN_EXTENDED_B

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_IPA_EXTENSIONS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_SPACING_MODIFIER_LETTERS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_COMBINING_DIACRITICAL_MARKS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_GREEK

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_CYRILLIC

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_ARMENIAN

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_HEBREW

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_ARABIC

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_SYRIAC

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_THAANA

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_DEVANAGARI

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_BENGALI

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_GURMUKHI

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_GUJARATI

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_ORIYA

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_TAMIL

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_TELUGU

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_KANNADA

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_MALAYALAM

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_SINHALA

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_THAI

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_LAO

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_TIBETAN

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_MYANMAR

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_GEORGIAN

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_HANGUL_JAMO

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_ETHIOPIC

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_CHEROKEE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_UNIFIED_CANADIAN_ABORIGINAL_SYLLABICS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_OGHAM

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_RUNIC

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_KHMER

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_MONGOLIAN

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_LATIN_EXTENDED_ADDITIONAL

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_GREEK_EXTENDED

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_GENERAL_PUNCTUATION

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_SUPERSCRIPTS_AND_SUBSCRIPTS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_CURRENCY_SYMBOLS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_COMBINING_MARKS_FOR_SYMBOLS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_LETTERLIKE_SYMBOLS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_NUMBER_FORMS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_ARROWS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_MATHEMATICAL_OPERATORS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_MISCELLANEOUS_TECHNICAL

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_CONTROL_PICTURES

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_OPTICAL_CHARACTER_RECOGNITION

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_ENCLOSED_ALPHANUMERICS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_BOX_DRAWING

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_BLOCK_ELEMENTS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_GEOMETRIC_SHAPES

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_MISCELLANEOUS_SYMBOLS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_DINGBATS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_BRAILLE_PATTERNS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_CJK_RADICALS_SUPPLEMENT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_KANGXI_RADICALS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_IDEOGRAPHIC_DESCRIPTION_CHARACTERS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_CJK_SYMBOLS_AND_PUNCTUATION

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_HIRAGANA

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_KATAKANA

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_BOPOMOFO

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_HANGUL_COMPATIBILITY_JAMO

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_KANBUN

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_BOPOMOFO_EXTENDED

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_ENCLOSED_CJK_LETTERS_AND_MONTHS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_CJK_COMPATIBILITY

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_CJK_UNIFIED_IDEOGRAPHS_EXTENSION_A

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_CJK_UNIFIED_IDEOGRAPHS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_YI_SYLLABLES

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_YI_RADICALS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_HANGUL_SYLLABLES

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_HIGH_SURROGATES

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_HIGH_PRIVATE_USE_SURROGATES

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_LOW_SURROGATES

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_PRIVATE_USE_AREA

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_PRIVATE_USE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_CJK_COMPATIBILITY_IDEOGRAPHS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_ALPHABETIC_PRESENTATION_FORMS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_ARABIC_PRESENTATION_FORMS_A

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_COMBINING_HALF_MARKS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_CJK_COMPATIBILITY_FORMS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_SMALL_FORM_VARIANTS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_ARABIC_PRESENTATION_FORMS_B

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_SPECIALS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_HALFWIDTH_AND_FULLWIDTH_FORMS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_OLD_ITALIC

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_GOTHIC

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_DESERET

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_BYZANTINE_MUSICAL_SYMBOLS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_MUSICAL_SYMBOLS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_MATHEMATICAL_ALPHANUMERIC_SYMBOLS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_CJK_UNIFIED_IDEOGRAPHS_EXTENSION_B

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_CJK_COMPATIBILITY_IDEOGRAPHS_SUPPLEMENT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_TAGS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_CYRILLIC_SUPPLEMENT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_CYRILLIC_SUPPLEMENTARY

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_TAGALOG

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_HANUNOO

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_BUHID

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_TAGBANWA

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_MISCELLANEOUS_MATHEMATICAL_SYMBOLS_A

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_SUPPLEMENTAL_ARROWS_A

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_SUPPLEMENTAL_ARROWS_B

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_MISCELLANEOUS_MATHEMATICAL_SYMBOLS_B

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_SUPPLEMENTAL_MATHEMATICAL_OPERATORS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_KATAKANA_PHONETIC_EXTENSIONS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_VARIATION_SELECTORS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_SUPPLEMENTARY_PRIVATE_USE_AREA_A

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_SUPPLEMENTARY_PRIVATE_USE_AREA_B

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_LIMBU

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_TAI_LE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_KHMER_SYMBOLS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_PHONETIC_EXTENSIONS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_MISCELLANEOUS_SYMBOLS_AND_ARROWS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_YIJING_HEXAGRAM_SYMBOLS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_LINEAR_B_SYLLABARY

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_LINEAR_B_IDEOGRAMS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_AEGEAN_NUMBERS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_UGARITIC

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_SHAVIAN

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_OSMANYA

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_CYPRIOT_SYLLABARY

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_TAI_XUAN_JING_SYMBOLS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_VARIATION_SELECTORS_SUPPLEMENT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_ANCIENT_GREEK_MUSICAL_NOTATION

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_ANCIENT_GREEK_NUMBERS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_ARABIC_SUPPLEMENT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_BUGINESE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_CJK_STROKES

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_COMBINING_DIACRITICAL_MARKS_SUPPLEMENT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_COPTIC

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_ETHIOPIC_EXTENDED

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_ETHIOPIC_SUPPLEMENT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_GEORGIAN_SUPPLEMENT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_GLAGOLITIC

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_KHAROSHTHI

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_MODIFIER_TONE_LETTERS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_NEW_TAI_LUE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_OLD_PERSIAN

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_PHONETIC_EXTENSIONS_SUPPLEMENT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_SUPPLEMENTAL_PUNCTUATION

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_SYLOTI_NAGRI

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_TIFINAGH

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_VERTICAL_FORMS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_NKO

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_BALINESE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_LATIN_EXTENDED_C

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_LATIN_EXTENDED_D

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_PHAGS_PA

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_PHOENICIAN

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_CUNEIFORM

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_CUNEIFORM_NUMBERS_AND_PUNCTUATION

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_COUNTING_ROD_NUMERALS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_SUNDANESE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_LEPCHA

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_OL_CHIKI

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_CYRILLIC_EXTENDED_A

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_VAI

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_CYRILLIC_EXTENDED_B

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_SAURASHTRA

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_KAYAH_LI

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_REJANG

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_CHAM

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_ANCIENT_SYMBOLS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_PHAISTOS_DISC

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_LYCIAN

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_CARIAN

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_LYDIAN

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_MAHJONG_TILES

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_DOMINO_TILES

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_SAMARITAN

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_UNIFIED_CANADIAN_ABORIGINAL_SYLLABICS_EXTENDED

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_TAI_THAM

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_VEDIC_EXTENSIONS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_LISU

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_BAMUM

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_COMMON_INDIC_NUMBER_FORMS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_DEVANAGARI_EXTENDED

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_HANGUL_JAMO_EXTENDED_A

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_JAVANESE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_MYANMAR_EXTENDED_A

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_TAI_VIET

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_MEETEI_MAYEK

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_HANGUL_JAMO_EXTENDED_B

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_IMPERIAL_ARAMAIC

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_OLD_SOUTH_ARABIAN

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_AVESTAN

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_INSCRIPTIONAL_PARTHIAN

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_INSCRIPTIONAL_PAHLAVI

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_OLD_TURKIC

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_RUMI_NUMERAL_SYMBOLS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_KAITHI

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_EGYPTIAN_HIEROGLYPHS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_ENCLOSED_ALPHANUMERIC_SUPPLEMENT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_ENCLOSED_IDEOGRAPHIC_SUPPLEMENT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_CJK_UNIFIED_IDEOGRAPHS_EXTENSION_C

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_MANDAIC

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_BATAK

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_ETHIOPIC_EXTENDED_A

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_BRAHMI

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_BAMUM_SUPPLEMENT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_KANA_SUPPLEMENT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_PLAYING_CARDS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_MISCELLANEOUS_SYMBOLS_AND_PICTOGRAPHS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_EMOTICONS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_TRANSPORT_AND_MAP_SYMBOLS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_ALCHEMICAL_SYMBOLS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_CJK_UNIFIED_IDEOGRAPHS_EXTENSION_D

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_ARABIC_EXTENDED_A

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_ARABIC_MATHEMATICAL_ALPHABETIC_SYMBOLS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_CHAKMA

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_MEETEI_MAYEK_EXTENSIONS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_MEROITIC_CURSIVE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_MEROITIC_HIEROGLYPHS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_MIAO

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_SHARADA

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_SORA_SOMPENG

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_SUNDANESE_SUPPLEMENT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_TAKRI

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_BASSA_VAH

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_CAUCASIAN_ALBANIAN

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_COPTIC_EPACT_NUMBERS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_COMBINING_DIACRITICAL_MARKS_EXTENDED

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_DUPLOYAN

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_ELBASAN

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_GEOMETRIC_SHAPES_EXTENDED

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_GRANTHA

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_KHOJKI

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_KHUDAWADI

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_LATIN_EXTENDED_E

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_LINEAR_A

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_MAHAJANI

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_MANICHAEAN

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_MENDE_KIKAKUI

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_MODI

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_MRO

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_MYANMAR_EXTENDED_B

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_NABATAEAN

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_OLD_NORTH_ARABIAN

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_OLD_PERMIC

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_ORNAMENTAL_DINGBATS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_PAHAWH_HMONG

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_PALMYRENE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_PAU_CIN_HAU

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_PSALTER_PAHLAVI

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_SHORTHAND_FORMAT_CONTROLS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_SIDDHAM

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_SINHALA_ARCHAIC_NUMBERS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_SUPPLEMENTAL_ARROWS_C

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_TIRHUTA

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_WARANG_CITI

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_COUNT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BLOCK_CODE_INVALID_CODE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BPT_NONE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BPT_OPEN

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BPT_CLOSE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::BPT_COUNT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::EA_NEUTRAL

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::EA_AMBIGUOUS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::EA_HALFWIDTH

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::EA_FULLWIDTH

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::EA_NARROW

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::EA_WIDE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::EA_COUNT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::UNICODE_CHAR_NAME

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::UNICODE_10_CHAR_NAME

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::EXTENDED_CHAR_NAME

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_NAME_ALIAS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::CHAR_NAME_CHOICE_COUNT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::SHORT_PROPERTY_NAME

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::LONG_PROPERTY_NAME

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::PROPERTY_NAME_CHOICE_COUNT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::DT_NONE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::DT_CANONICAL

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::DT_COMPAT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::DT_CIRCLE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::DT_FINAL

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::DT_FONT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::DT_FRACTION

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::DT_INITIAL

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::DT_ISOLATED

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::DT_MEDIAL

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::DT_NARROW

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::DT_NOBREAK

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::DT_SMALL

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::DT_SQUARE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::DT_SUB

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::DT_SUPER

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::DT_VERTICAL

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::DT_WIDE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::DT_COUNT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JT_NON_JOINING

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JT_JOIN_CAUSING

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JT_DUAL_JOINING

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JT_LEFT_JOINING

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JT_RIGHT_JOINING

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JT_TRANSPARENT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JT_COUNT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_NO_JOINING_GROUP

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_AIN

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_ALAPH

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_ALEF

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_BEH

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_BETH

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_DAL

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_DALATH_RISH

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_E

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_FEH

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_FINAL_SEMKATH

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_GAF

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_GAMAL

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_HAH

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_TEH_MARBUTA_GOAL

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_HAMZA_ON_HEH_GOAL

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_HE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_HEH

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_HEH_GOAL

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_HETH

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_KAF

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_KAPH

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_KNOTTED_HEH

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_LAM

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_LAMADH

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_MEEM

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_MIM

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_NOON

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_NUN

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_PE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_QAF

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_QAPH

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_REH

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_REVERSED_PE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_SAD

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_SADHE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_SEEN

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_SEMKATH

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_SHIN

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_SWASH_KAF

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_SYRIAC_WAW

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_TAH

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_TAW

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_TEH_MARBUTA

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_TETH

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_WAW

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_YEH

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_YEH_BARREE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_YEH_WITH_TAIL

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_YUDH

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_YUDH_HE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_ZAIN

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_FE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_KHAPH

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_ZHAIN

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_BURUSHASKI_YEH_BARREE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_FARSI_YEH

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_NYA

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_ROHINGYA_YEH

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_MANICHAEAN_ALEPH

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_MANICHAEAN_AYIN

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_MANICHAEAN_BETH

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_MANICHAEAN_DALETH

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_MANICHAEAN_DHAMEDH

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_MANICHAEAN_FIVE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_MANICHAEAN_GIMEL

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_MANICHAEAN_HETH

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_MANICHAEAN_HUNDRED

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_MANICHAEAN_KAPH

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_MANICHAEAN_LAMEDH

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_MANICHAEAN_MEM

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_MANICHAEAN_NUN

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_MANICHAEAN_ONE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_MANICHAEAN_PE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_MANICHAEAN_QOPH

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_MANICHAEAN_RESH

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_MANICHAEAN_SADHE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_MANICHAEAN_SAMEKH

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_MANICHAEAN_TAW

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_MANICHAEAN_TEN

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_MANICHAEAN_TETH

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_MANICHAEAN_THAMEDH

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_MANICHAEAN_TWENTY

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_MANICHAEAN_WAW

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_MANICHAEAN_YODH

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_MANICHAEAN_ZAYIN

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_STRAIGHT_WAW

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::JG_COUNT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::GCB_OTHER

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::GCB_CONTROL

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::GCB_CR

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::GCB_EXTEND

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::GCB_L

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::GCB_LF

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::GCB_LV

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::GCB_LVT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::GCB_T

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::GCB_V

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::GCB_SPACING_MARK

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::GCB_PREPEND

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::GCB_REGIONAL_INDICATOR

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::GCB_COUNT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::WB_OTHER

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::WB_ALETTER

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::WB_FORMAT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::WB_KATAKANA

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::WB_MIDLETTER

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::WB_MIDNUM

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::WB_NUMERIC

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::WB_EXTENDNUMLET

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::WB_CR

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::WB_EXTEND

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::WB_LF

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::WB_MIDNUMLET

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::WB_NEWLINE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::WB_REGIONAL_INDICATOR

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::WB_HEBREW_LETTER

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::WB_SINGLE_QUOTE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::WB_DOUBLE_QUOTE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::WB_COUNT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::SB_OTHER

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::SB_ATERM

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::SB_CLOSE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::SB_FORMAT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::SB_LOWER

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::SB_NUMERIC

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::SB_OLETTER

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::SB_SEP

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::SB_SP

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::SB_STERM

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::SB_UPPER

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::SB_CR

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::SB_EXTEND

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::SB_LF

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::SB_SCONTINUE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::SB_COUNT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::LB_UNKNOWN

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::LB_AMBIGUOUS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::LB_ALPHABETIC

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::LB_BREAK_BOTH

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::LB_BREAK_AFTER

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::LB_BREAK_BEFORE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::LB_MANDATORY_BREAK

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::LB_CONTINGENT_BREAK

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::LB_CLOSE_PUNCTUATION

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::LB_COMBINING_MARK

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::LB_CARRIAGE_RETURN

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::LB_EXCLAMATION

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::LB_GLUE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::LB_HYPHEN

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::LB_IDEOGRAPHIC

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::LB_INSEPARABLE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::LB_INSEPERABLE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::LB_INFIX_NUMERIC

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::LB_LINE_FEED

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::LB_NONSTARTER

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::LB_NUMERIC

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::LB_OPEN_PUNCTUATION

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::LB_POSTFIX_NUMERIC

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::LB_PREFIX_NUMERIC

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::LB_QUOTATION

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::LB_COMPLEX_CONTEXT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::LB_SURROGATE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::LB_SPACE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::LB_BREAK_SYMBOLS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::LB_ZWSPACE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::LB_NEXT_LINE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::LB_WORD_JOINER

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::LB_H2

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::LB_H3

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::LB_JL

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::LB_JT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::LB_JV

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::LB_CLOSE_PARENTHESIS

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::LB_CONDITIONAL_JAPANESE_STARTER

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::LB_HEBREW_LETTER

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::LB_REGIONAL_INDICATOR

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::LB_COUNT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::NT_NONE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::NT_DECIMAL

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::NT_DIGIT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::NT_NUMERIC

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::NT_COUNT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::HST_NOT_APPLICABLE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::HST_LEADING_JAMO

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::HST_VOWEL_JAMO

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::HST_TRAILING_JAMO

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::HST_LV_SYLLABLE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::HST_LVT_SYLLABLE

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::HST_COUNT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::FOLD_CASE_DEFAULT

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

IntlChar::FOLD_CASE_EXCLUDE_SPECIAL_I

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

## Predefined Constants

<div data-wrapper="1" role="class">

`IntlChar::UNICODE_VERSION` `string`  

`IntlChar::CODEPOINT_MIN` `int`  

`IntlChar::CODEPOINT_MAX` `int`  

`IntlChar::NO_NUMERIC_VALUE` `int`  
Special value that is returned by IntlChar::getNumericValue when no numeric value is defined for a code point.

`IntlChar::PROPERTY_ALPHABETIC` `int`  

`IntlChar::PROPERTY_BINARY_START` `int`  

`IntlChar::PROPERTY_ASCII_HEX_DIGIT` `int`  

`IntlChar::PROPERTY_BIDI_CONTROL` `int`  

`IntlChar::PROPERTY_BIDI_MIRRORED` `int`  

`IntlChar::PROPERTY_DASH` `int`  

`IntlChar::PROPERTY_DEFAULT_IGNORABLE_CODE_POINT` `int`  

`IntlChar::PROPERTY_DEPRECATED` `int`  

`IntlChar::PROPERTY_DIACRITIC` `int`  

`IntlChar::PROPERTY_EXTENDER` `int`  

`IntlChar::PROPERTY_FULL_COMPOSITION_EXCLUSION` `int`  

`IntlChar::PROPERTY_GRAPHEME_BASE` `int`  

`IntlChar::PROPERTY_GRAPHEME_EXTEND` `int`  

`IntlChar::PROPERTY_GRAPHEME_LINK` `int`  

`IntlChar::PROPERTY_HEX_DIGIT` `int`  

`IntlChar::PROPERTY_HYPHEN` `int`  

`IntlChar::PROPERTY_ID_CONTINUE` `int`  

`IntlChar::PROPERTY_ID_START` `int`  

`IntlChar::PROPERTY_IDEOGRAPHIC` `int`  

`IntlChar::PROPERTY_IDS_BINARY_OPERATOR` `int`  

`IntlChar::PROPERTY_IDS_TRINARY_OPERATOR` `int`  

`IntlChar::PROPERTY_IDS_UNARY_OPERATOR` `int`  
For programmatic determination of Ideographic Description Sequences. Available as of PHP 8.4.0.

`IntlChar::PROPERTY_ID_COMPAT_MATH_START` `int`  
Used in mathematical identifier profile in UAX 31. Available as of PHP 8.4.0.

`IntlChar::PROPERTY_ID_COMPAT_MATH_CONTINUE` `int`  
Used in mathematical identifier profile in UAX 31. Available as of PHP 8.4.0.

`IntlChar::PROPERTY_JOIN_CONTROL` `int`  

`IntlChar::PROPERTY_LOGICAL_ORDER_EXCEPTION` `int`  

`IntlChar::PROPERTY_LOWERCASE` `int`  

`IntlChar::PROPERTY_MATH` `int`  

`IntlChar::PROPERTY_NONCHARACTER_CODE_POINT` `int`  

`IntlChar::PROPERTY_QUOTATION_MARK` `int`  

`IntlChar::PROPERTY_RADICAL` `int`  

`IntlChar::PROPERTY_SOFT_DOTTED` `int`  

`IntlChar::PROPERTY_TERMINAL_PUNCTUATION` `int`  

`IntlChar::PROPERTY_UNIFIED_IDEOGRAPH` `int`  

`IntlChar::PROPERTY_UPPERCASE` `int`  

`IntlChar::PROPERTY_WHITE_SPACE` `int`  

`IntlChar::PROPERTY_XID_CONTINUE` `int`  

`IntlChar::PROPERTY_XID_START` `int`  

`IntlChar::PROPERTY_CASE_SENSITIVE` `int`  

`IntlChar::PROPERTY_S_TERM` `int`  

`IntlChar::PROPERTY_VARIATION_SELECTOR` `int`  

`IntlChar::PROPERTY_NFD_INERT` `int`  

`IntlChar::PROPERTY_NFKD_INERT` `int`  

`IntlChar::PROPERTY_NFC_INERT` `int`  

`IntlChar::PROPERTY_NFKC_INERT` `int`  

`IntlChar::PROPERTY_SEGMENT_STARTER` `int`  

`IntlChar::PROPERTY_PATTERN_SYNTAX` `int`  

`IntlChar::PROPERTY_PATTERN_WHITE_SPACE` `int`  

`IntlChar::PROPERTY_POSIX_ALNUM` `int`  

`IntlChar::PROPERTY_POSIX_BLANK` `int`  

`IntlChar::PROPERTY_POSIX_GRAPH` `int`  

`IntlChar::PROPERTY_POSIX_PRINT` `int`  

`IntlChar::PROPERTY_POSIX_XDIGIT` `int`  

`IntlChar::PROPERTY_CASED` `int`  

`IntlChar::PROPERTY_CASE_IGNORABLE` `int`  

`IntlChar::PROPERTY_CHANGES_WHEN_LOWERCASED` `int`  

`IntlChar::PROPERTY_CHANGES_WHEN_UPPERCASED` `int`  

`IntlChar::PROPERTY_CHANGES_WHEN_TITLECASED` `int`  

`IntlChar::PROPERTY_CHANGES_WHEN_CASEFOLDED` `int`  

`IntlChar::PROPERTY_CHANGES_WHEN_CASEMAPPED` `int`  

`IntlChar::PROPERTY_CHANGES_WHEN_NFKC_CASEFOLDED` `int`  

`IntlChar::PROPERTY_BINARY_LIMIT` `int`  

`IntlChar::PROPERTY_BIDI_CLASS` `int`  

`IntlChar::PROPERTY_INT_START` `int`  

`IntlChar::PROPERTY_BLOCK` `int`  

`IntlChar::PROPERTY_CANONICAL_COMBINING_CLASS` `int`  

`IntlChar::PROPERTY_DECOMPOSITION_TYPE` `int`  

`IntlChar::PROPERTY_EAST_ASIAN_WIDTH` `int`  

`IntlChar::PROPERTY_GENERAL_CATEGORY` `int`  

`IntlChar::PROPERTY_JOINING_GROUP` `int`  

`IntlChar::PROPERTY_JOINING_TYPE` `int`  

`IntlChar::PROPERTY_LINE_BREAK` `int`  

`IntlChar::PROPERTY_NUMERIC_TYPE` `int`  

`IntlChar::PROPERTY_SCRIPT` `int`  

`IntlChar::PROPERTY_HANGUL_SYLLABLE_TYPE` `int`  

`IntlChar::PROPERTY_NFD_QUICK_CHECK` `int`  

`IntlChar::PROPERTY_NFKD_QUICK_CHECK` `int`  

`IntlChar::PROPERTY_NFC_QUICK_CHECK` `int`  

`IntlChar::PROPERTY_NFKC_QUICK_CHECK` `int`  

`IntlChar::PROPERTY_LEAD_CANONICAL_COMBINING_CLASS` `int`  

`IntlChar::PROPERTY_TRAIL_CANONICAL_COMBINING_CLASS` `int`  

`IntlChar::PROPERTY_GRAPHEME_CLUSTER_BREAK` `int`  

`IntlChar::PROPERTY_SENTENCE_BREAK` `int`  

`IntlChar::PROPERTY_WORD_BREAK` `int`  

`IntlChar::PROPERTY_BIDI_PAIRED_BRACKET_TYPE` `int`  

`IntlChar::PROPERTY_INT_LIMIT` `int`  

`IntlChar::PROPERTY_GENERAL_CATEGORY_MASK` `int`  

`IntlChar::PROPERTY_MASK_START` `int`  

`IntlChar::PROPERTY_MASK_LIMIT` `int`  

`IntlChar::PROPERTY_NUMERIC_VALUE` `int`  

`IntlChar::PROPERTY_DOUBLE_START` `int`  

`IntlChar::PROPERTY_DOUBLE_LIMIT` `int`  

`IntlChar::PROPERTY_AGE` `int`  

`IntlChar::PROPERTY_STRING_START` `int`  

`IntlChar::PROPERTY_BIDI_MIRRORING_GLYPH` `int`  

`IntlChar::PROPERTY_CASE_FOLDING` `int`  

`IntlChar::PROPERTY_ISO_COMMENT` `int`  

`IntlChar::PROPERTY_LOWERCASE_MAPPING` `int`  

`IntlChar::PROPERTY_NAME` `int`  

`IntlChar::PROPERTY_SIMPLE_CASE_FOLDING` `int`  

`IntlChar::PROPERTY_SIMPLE_LOWERCASE_MAPPING` `int`  

`IntlChar::PROPERTY_SIMPLE_TITLECASE_MAPPING` `int`  

`IntlChar::PROPERTY_SIMPLE_UPPERCASE_MAPPING` `int`  

`IntlChar::PROPERTY_TITLECASE_MAPPING` `int`  

`IntlChar::PROPERTY_UNICODE_1_NAME` `int`  

`IntlChar::PROPERTY_UPPERCASE_MAPPING` `int`  

`IntlChar::PROPERTY_BIDI_PAIRED_BRACKET` `int`  

`IntlChar::PROPERTY_STRING_LIMIT` `int`  

`IntlChar::PROPERTY_SCRIPT_EXTENSIONS` `int`  

`IntlChar::PROPERTY_OTHER_PROPERTY_START` `int`  

`IntlChar::PROPERTY_OTHER_PROPERTY_LIMIT` `int`  

`IntlChar::PROPERTY_INVALID_CODE` `int`  

`IntlChar::CHAR_CATEGORY_UNASSIGNED` `int`  

`IntlChar::CHAR_CATEGORY_GENERAL_OTHER_TYPES` `int`  

`IntlChar::CHAR_CATEGORY_UPPERCASE_LETTER` `int`  

`IntlChar::CHAR_CATEGORY_LOWERCASE_LETTER` `int`  

`IntlChar::CHAR_CATEGORY_TITLECASE_LETTER` `int`  

`IntlChar::CHAR_CATEGORY_MODIFIER_LETTER` `int`  

`IntlChar::CHAR_CATEGORY_OTHER_LETTER` `int`  

`IntlChar::CHAR_CATEGORY_NON_SPACING_MARK` `int`  

`IntlChar::CHAR_CATEGORY_ENCLOSING_MARK` `int`  

`IntlChar::CHAR_CATEGORY_COMBINING_SPACING_MARK` `int`  

`IntlChar::CHAR_CATEGORY_DECIMAL_DIGIT_NUMBER` `int`  

`IntlChar::CHAR_CATEGORY_LETTER_NUMBER` `int`  

`IntlChar::CHAR_CATEGORY_OTHER_NUMBER` `int`  

`IntlChar::CHAR_CATEGORY_SPACE_SEPARATOR` `int`  

`IntlChar::CHAR_CATEGORY_LINE_SEPARATOR` `int`  

`IntlChar::CHAR_CATEGORY_PARAGRAPH_SEPARATOR` `int`  

`IntlChar::CHAR_CATEGORY_CONTROL_CHAR` `int`  

`IntlChar::CHAR_CATEGORY_FORMAT_CHAR` `int`  

`IntlChar::CHAR_CATEGORY_PRIVATE_USE_CHAR` `int`  

`IntlChar::CHAR_CATEGORY_SURROGATE` `int`  

`IntlChar::CHAR_CATEGORY_DASH_PUNCTUATION` `int`  

`IntlChar::CHAR_CATEGORY_START_PUNCTUATION` `int`  

`IntlChar::CHAR_CATEGORY_END_PUNCTUATION` `int`  

`IntlChar::CHAR_CATEGORY_CONNECTOR_PUNCTUATION` `int`  

`IntlChar::CHAR_CATEGORY_OTHER_PUNCTUATION` `int`  

`IntlChar::CHAR_CATEGORY_MATH_SYMBOL` `int`  

`IntlChar::CHAR_CATEGORY_CURRENCY_SYMBOL` `int`  

`IntlChar::CHAR_CATEGORY_MODIFIER_SYMBOL` `int`  

`IntlChar::CHAR_CATEGORY_OTHER_SYMBOL` `int`  

`IntlChar::CHAR_CATEGORY_INITIAL_PUNCTUATION` `int`  

`IntlChar::CHAR_CATEGORY_FINAL_PUNCTUATION` `int`  

`IntlChar::CHAR_CATEGORY_CHAR_CATEGORY_COUNT` `int`  

`IntlChar::CHAR_DIRECTION_LEFT_TO_RIGHT` `int`  

`IntlChar::CHAR_DIRECTION_RIGHT_TO_LEFT` `int`  

`IntlChar::CHAR_DIRECTION_EUROPEAN_NUMBER` `int`  

`IntlChar::CHAR_DIRECTION_EUROPEAN_NUMBER_SEPARATOR` `int`  

`IntlChar::CHAR_DIRECTION_EUROPEAN_NUMBER_TERMINATOR` `int`  

`IntlChar::CHAR_DIRECTION_ARABIC_NUMBER` `int`  

`IntlChar::CHAR_DIRECTION_COMMON_NUMBER_SEPARATOR` `int`  

`IntlChar::CHAR_DIRECTION_BLOCK_SEPARATOR` `int`  

`IntlChar::CHAR_DIRECTION_SEGMENT_SEPARATOR` `int`  

`IntlChar::CHAR_DIRECTION_WHITE_SPACE_NEUTRAL` `int`  

`IntlChar::CHAR_DIRECTION_OTHER_NEUTRAL` `int`  

`IntlChar::CHAR_DIRECTION_LEFT_TO_RIGHT_EMBEDDING` `int`  

`IntlChar::CHAR_DIRECTION_LEFT_TO_RIGHT_OVERRIDE` `int`  

`IntlChar::CHAR_DIRECTION_RIGHT_TO_LEFT_ARABIC` `int`  

`IntlChar::CHAR_DIRECTION_RIGHT_TO_LEFT_EMBEDDING` `int`  

`IntlChar::CHAR_DIRECTION_RIGHT_TO_LEFT_OVERRIDE` `int`  

`IntlChar::CHAR_DIRECTION_POP_DIRECTIONAL_FORMAT` `int`  

`IntlChar::CHAR_DIRECTION_DIR_NON_SPACING_MARK` `int`  

`IntlChar::CHAR_DIRECTION_BOUNDARY_NEUTRAL` `int`  

`IntlChar::CHAR_DIRECTION_FIRST_STRONG_ISOLATE` `int`  

`IntlChar::CHAR_DIRECTION_LEFT_TO_RIGHT_ISOLATE` `int`  

`IntlChar::CHAR_DIRECTION_RIGHT_TO_LEFT_ISOLATE` `int`  

`IntlChar::CHAR_DIRECTION_POP_DIRECTIONAL_ISOLATE` `int`  

`IntlChar::CHAR_DIRECTION_CHAR_DIRECTION_COUNT` `int`  

`IntlChar::BLOCK_CODE_NO_BLOCK` `int`  

`IntlChar::BLOCK_CODE_BASIC_LATIN` `int`  

`IntlChar::BLOCK_CODE_LATIN_1_SUPPLEMENT` `int`  

`IntlChar::BLOCK_CODE_LATIN_EXTENDED_A` `int`  

`IntlChar::BLOCK_CODE_LATIN_EXTENDED_B` `int`  

`IntlChar::BLOCK_CODE_IPA_EXTENSIONS` `int`  

`IntlChar::BLOCK_CODE_SPACING_MODIFIER_LETTERS` `int`  

`IntlChar::BLOCK_CODE_COMBINING_DIACRITICAL_MARKS` `int`  

`IntlChar::BLOCK_CODE_GREEK` `int`  

`IntlChar::BLOCK_CODE_CYRILLIC` `int`  

`IntlChar::BLOCK_CODE_ARMENIAN` `int`  

`IntlChar::BLOCK_CODE_HEBREW` `int`  

`IntlChar::BLOCK_CODE_ARABIC` `int`  

`IntlChar::BLOCK_CODE_SYRIAC` `int`  

`IntlChar::BLOCK_CODE_THAANA` `int`  

`IntlChar::BLOCK_CODE_DEVANAGARI` `int`  

`IntlChar::BLOCK_CODE_BENGALI` `int`  

`IntlChar::BLOCK_CODE_GURMUKHI` `int`  

`IntlChar::BLOCK_CODE_GUJARATI` `int`  

`IntlChar::BLOCK_CODE_ORIYA` `int`  

`IntlChar::BLOCK_CODE_TAMIL` `int`  

`IntlChar::BLOCK_CODE_TELUGU` `int`  

`IntlChar::BLOCK_CODE_KANNADA` `int`  

`IntlChar::BLOCK_CODE_MALAYALAM` `int`  

`IntlChar::BLOCK_CODE_SINHALA` `int`  

`IntlChar::BLOCK_CODE_THAI` `int`  

`IntlChar::BLOCK_CODE_LAO` `int`  

`IntlChar::BLOCK_CODE_TIBETAN` `int`  

`IntlChar::BLOCK_CODE_MYANMAR` `int`  

`IntlChar::BLOCK_CODE_GEORGIAN` `int`  

`IntlChar::BLOCK_CODE_HANGUL_JAMO` `int`  

`IntlChar::BLOCK_CODE_ETHIOPIC` `int`  

`IntlChar::BLOCK_CODE_CHEROKEE` `int`  

`IntlChar::BLOCK_CODE_UNIFIED_CANADIAN_ABORIGINAL_SYLLABICS` `int`  

`IntlChar::BLOCK_CODE_OGHAM` `int`  

`IntlChar::BLOCK_CODE_RUNIC` `int`  

`IntlChar::BLOCK_CODE_KHMER` `int`  

`IntlChar::BLOCK_CODE_MONGOLIAN` `int`  

`IntlChar::BLOCK_CODE_LATIN_EXTENDED_ADDITIONAL` `int`  

`IntlChar::BLOCK_CODE_GREEK_EXTENDED` `int`  

`IntlChar::BLOCK_CODE_GENERAL_PUNCTUATION` `int`  

`IntlChar::BLOCK_CODE_SUPERSCRIPTS_AND_SUBSCRIPTS` `int`  

`IntlChar::BLOCK_CODE_CURRENCY_SYMBOLS` `int`  

`IntlChar::BLOCK_CODE_COMBINING_MARKS_FOR_SYMBOLS` `int`  

`IntlChar::BLOCK_CODE_LETTERLIKE_SYMBOLS` `int`  

`IntlChar::BLOCK_CODE_NUMBER_FORMS` `int`  

`IntlChar::BLOCK_CODE_ARROWS` `int`  

`IntlChar::BLOCK_CODE_MATHEMATICAL_OPERATORS` `int`  

`IntlChar::BLOCK_CODE_MISCELLANEOUS_TECHNICAL` `int`  

`IntlChar::BLOCK_CODE_CONTROL_PICTURES` `int`  

`IntlChar::BLOCK_CODE_OPTICAL_CHARACTER_RECOGNITION` `int`  

`IntlChar::BLOCK_CODE_ENCLOSED_ALPHANUMERICS` `int`  

`IntlChar::BLOCK_CODE_BOX_DRAWING` `int`  

`IntlChar::BLOCK_CODE_BLOCK_ELEMENTS` `int`  

`IntlChar::BLOCK_CODE_GEOMETRIC_SHAPES` `int`  

`IntlChar::BLOCK_CODE_MISCELLANEOUS_SYMBOLS` `int`  

`IntlChar::BLOCK_CODE_DINGBATS` `int`  

`IntlChar::BLOCK_CODE_BRAILLE_PATTERNS` `int`  

`IntlChar::BLOCK_CODE_CJK_RADICALS_SUPPLEMENT` `int`  

`IntlChar::BLOCK_CODE_KANGXI_RADICALS` `int`  

`IntlChar::BLOCK_CODE_IDEOGRAPHIC_DESCRIPTION_CHARACTERS` `int`  

`IntlChar::BLOCK_CODE_CJK_SYMBOLS_AND_PUNCTUATION` `int`  

`IntlChar::BLOCK_CODE_HIRAGANA` `int`  

`IntlChar::BLOCK_CODE_KATAKANA` `int`  

`IntlChar::BLOCK_CODE_BOPOMOFO` `int`  

`IntlChar::BLOCK_CODE_HANGUL_COMPATIBILITY_JAMO` `int`  

`IntlChar::BLOCK_CODE_KANBUN` `int`  

`IntlChar::BLOCK_CODE_BOPOMOFO_EXTENDED` `int`  

`IntlChar::BLOCK_CODE_ENCLOSED_CJK_LETTERS_AND_MONTHS` `int`  

`IntlChar::BLOCK_CODE_CJK_COMPATIBILITY` `int`  

`IntlChar::BLOCK_CODE_CJK_UNIFIED_IDEOGRAPHS_EXTENSION_A` `int`  

`IntlChar::BLOCK_CODE_CJK_UNIFIED_IDEOGRAPHS` `int`  

`IntlChar::BLOCK_CODE_YI_SYLLABLES` `int`  

`IntlChar::BLOCK_CODE_YI_RADICALS` `int`  

`IntlChar::BLOCK_CODE_HANGUL_SYLLABLES` `int`  

`IntlChar::BLOCK_CODE_HIGH_SURROGATES` `int`  

`IntlChar::BLOCK_CODE_HIGH_PRIVATE_USE_SURROGATES` `int`  

`IntlChar::BLOCK_CODE_LOW_SURROGATES` `int`  

`IntlChar::BLOCK_CODE_PRIVATE_USE_AREA` `int`  

`IntlChar::BLOCK_CODE_PRIVATE_USE` `int`  

`IntlChar::BLOCK_CODE_CJK_COMPATIBILITY_IDEOGRAPHS` `int`  

`IntlChar::BLOCK_CODE_ALPHABETIC_PRESENTATION_FORMS` `int`  

`IntlChar::BLOCK_CODE_ARABIC_PRESENTATION_FORMS_A` `int`  

`IntlChar::BLOCK_CODE_COMBINING_HALF_MARKS` `int`  

`IntlChar::BLOCK_CODE_CJK_COMPATIBILITY_FORMS` `int`  

`IntlChar::BLOCK_CODE_SMALL_FORM_VARIANTS` `int`  

`IntlChar::BLOCK_CODE_ARABIC_PRESENTATION_FORMS_B` `int`  

`IntlChar::BLOCK_CODE_SPECIALS` `int`  

`IntlChar::BLOCK_CODE_HALFWIDTH_AND_FULLWIDTH_FORMS` `int`  

`IntlChar::BLOCK_CODE_OLD_ITALIC` `int`  

`IntlChar::BLOCK_CODE_GOTHIC` `int`  

`IntlChar::BLOCK_CODE_DESERET` `int`  

`IntlChar::BLOCK_CODE_BYZANTINE_MUSICAL_SYMBOLS` `int`  

`IntlChar::BLOCK_CODE_MUSICAL_SYMBOLS` `int`  

`IntlChar::BLOCK_CODE_MATHEMATICAL_ALPHANUMERIC_SYMBOLS` `int`  

`IntlChar::BLOCK_CODE_CJK_UNIFIED_IDEOGRAPHS_EXTENSION_B` `int`  

`IntlChar::BLOCK_CODE_CJK_COMPATIBILITY_IDEOGRAPHS_SUPPLEMENT` `int`  

`IntlChar::BLOCK_CODE_TAGS` `int`  

`IntlChar::BLOCK_CODE_CYRILLIC_SUPPLEMENT` `int`  

`IntlChar::BLOCK_CODE_CYRILLIC_SUPPLEMENTARY` `int`  

`IntlChar::BLOCK_CODE_TAGALOG` `int`  

`IntlChar::BLOCK_CODE_HANUNOO` `int`  

`IntlChar::BLOCK_CODE_BUHID` `int`  

`IntlChar::BLOCK_CODE_TAGBANWA` `int`  

`IntlChar::BLOCK_CODE_MISCELLANEOUS_MATHEMATICAL_SYMBOLS_A` `int`  

`IntlChar::BLOCK_CODE_SUPPLEMENTAL_ARROWS_A` `int`  

`IntlChar::BLOCK_CODE_SUPPLEMENTAL_ARROWS_B` `int`  

`IntlChar::BLOCK_CODE_MISCELLANEOUS_MATHEMATICAL_SYMBOLS_B` `int`  

`IntlChar::BLOCK_CODE_SUPPLEMENTAL_MATHEMATICAL_OPERATORS` `int`  

`IntlChar::BLOCK_CODE_KATAKANA_PHONETIC_EXTENSIONS` `int`  

`IntlChar::BLOCK_CODE_VARIATION_SELECTORS` `int`  

`IntlChar::BLOCK_CODE_SUPPLEMENTARY_PRIVATE_USE_AREA_A` `int`  

`IntlChar::BLOCK_CODE_SUPPLEMENTARY_PRIVATE_USE_AREA_B` `int`  

`IntlChar::BLOCK_CODE_LIMBU` `int`  

`IntlChar::BLOCK_CODE_TAI_LE` `int`  

`IntlChar::BLOCK_CODE_KHMER_SYMBOLS` `int`  

`IntlChar::BLOCK_CODE_PHONETIC_EXTENSIONS` `int`  

`IntlChar::BLOCK_CODE_MISCELLANEOUS_SYMBOLS_AND_ARROWS` `int`  

`IntlChar::BLOCK_CODE_YIJING_HEXAGRAM_SYMBOLS` `int`  

`IntlChar::BLOCK_CODE_LINEAR_B_SYLLABARY` `int`  

`IntlChar::BLOCK_CODE_LINEAR_B_IDEOGRAMS` `int`  

`IntlChar::BLOCK_CODE_AEGEAN_NUMBERS` `int`  

`IntlChar::BLOCK_CODE_UGARITIC` `int`  

`IntlChar::BLOCK_CODE_SHAVIAN` `int`  

`IntlChar::BLOCK_CODE_OSMANYA` `int`  

`IntlChar::BLOCK_CODE_CYPRIOT_SYLLABARY` `int`  

`IntlChar::BLOCK_CODE_TAI_XUAN_JING_SYMBOLS` `int`  

`IntlChar::BLOCK_CODE_VARIATION_SELECTORS_SUPPLEMENT` `int`  

`IntlChar::BLOCK_CODE_ANCIENT_GREEK_MUSICAL_NOTATION` `int`  

`IntlChar::BLOCK_CODE_ANCIENT_GREEK_NUMBERS` `int`  

`IntlChar::BLOCK_CODE_ARABIC_SUPPLEMENT` `int`  

`IntlChar::BLOCK_CODE_BUGINESE` `int`  

`IntlChar::BLOCK_CODE_CJK_STROKES` `int`  

`IntlChar::BLOCK_CODE_COMBINING_DIACRITICAL_MARKS_SUPPLEMENT` `int`  

`IntlChar::BLOCK_CODE_COPTIC` `int`  

`IntlChar::BLOCK_CODE_ETHIOPIC_EXTENDED` `int`  

`IntlChar::BLOCK_CODE_ETHIOPIC_SUPPLEMENT` `int`  

`IntlChar::BLOCK_CODE_GEORGIAN_SUPPLEMENT` `int`  

`IntlChar::BLOCK_CODE_GLAGOLITIC` `int`  

`IntlChar::BLOCK_CODE_KHAROSHTHI` `int`  

`IntlChar::BLOCK_CODE_MODIFIER_TONE_LETTERS` `int`  

`IntlChar::BLOCK_CODE_NEW_TAI_LUE` `int`  

`IntlChar::BLOCK_CODE_OLD_PERSIAN` `int`  

`IntlChar::BLOCK_CODE_PHONETIC_EXTENSIONS_SUPPLEMENT` `int`  

`IntlChar::BLOCK_CODE_SUPPLEMENTAL_PUNCTUATION` `int`  

`IntlChar::BLOCK_CODE_SYLOTI_NAGRI` `int`  

`IntlChar::BLOCK_CODE_TIFINAGH` `int`  

`IntlChar::BLOCK_CODE_VERTICAL_FORMS` `int`  

`IntlChar::BLOCK_CODE_NKO` `int`  

`IntlChar::BLOCK_CODE_BALINESE` `int`  

`IntlChar::BLOCK_CODE_LATIN_EXTENDED_C` `int`  

`IntlChar::BLOCK_CODE_LATIN_EXTENDED_D` `int`  

`IntlChar::BLOCK_CODE_PHAGS_PA` `int`  

`IntlChar::BLOCK_CODE_PHOENICIAN` `int`  

`IntlChar::BLOCK_CODE_CUNEIFORM` `int`  

`IntlChar::BLOCK_CODE_CUNEIFORM_NUMBERS_AND_PUNCTUATION` `int`  

`IntlChar::BLOCK_CODE_COUNTING_ROD_NUMERALS` `int`  

`IntlChar::BLOCK_CODE_SUNDANESE` `int`  

`IntlChar::BLOCK_CODE_LEPCHA` `int`  

`IntlChar::BLOCK_CODE_OL_CHIKI` `int`  

`IntlChar::BLOCK_CODE_CYRILLIC_EXTENDED_A` `int`  

`IntlChar::BLOCK_CODE_VAI` `int`  

`IntlChar::BLOCK_CODE_CYRILLIC_EXTENDED_B` `int`  

`IntlChar::BLOCK_CODE_SAURASHTRA` `int`  

`IntlChar::BLOCK_CODE_KAYAH_LI` `int`  

`IntlChar::BLOCK_CODE_REJANG` `int`  

`IntlChar::BLOCK_CODE_CHAM` `int`  

`IntlChar::BLOCK_CODE_ANCIENT_SYMBOLS` `int`  

`IntlChar::BLOCK_CODE_PHAISTOS_DISC` `int`  

`IntlChar::BLOCK_CODE_LYCIAN` `int`  

`IntlChar::BLOCK_CODE_CARIAN` `int`  

`IntlChar::BLOCK_CODE_LYDIAN` `int`  

`IntlChar::BLOCK_CODE_MAHJONG_TILES` `int`  

`IntlChar::BLOCK_CODE_DOMINO_TILES` `int`  

`IntlChar::BLOCK_CODE_SAMARITAN` `int`  

`IntlChar::BLOCK_CODE_UNIFIED_CANADIAN_ABORIGINAL_SYLLABICS_EXTENDED` `int`  

`IntlChar::BLOCK_CODE_TAI_THAM` `int`  

`IntlChar::BLOCK_CODE_VEDIC_EXTENSIONS` `int`  

`IntlChar::BLOCK_CODE_LISU` `int`  

`IntlChar::BLOCK_CODE_BAMUM` `int`  

`IntlChar::BLOCK_CODE_COMMON_INDIC_NUMBER_FORMS` `int`  

`IntlChar::BLOCK_CODE_DEVANAGARI_EXTENDED` `int`  

`IntlChar::BLOCK_CODE_HANGUL_JAMO_EXTENDED_A` `int`  

`IntlChar::BLOCK_CODE_JAVANESE` `int`  

`IntlChar::BLOCK_CODE_MYANMAR_EXTENDED_A` `int`  

`IntlChar::BLOCK_CODE_TAI_VIET` `int`  

`IntlChar::BLOCK_CODE_MEETEI_MAYEK` `int`  

`IntlChar::BLOCK_CODE_HANGUL_JAMO_EXTENDED_B` `int`  

`IntlChar::BLOCK_CODE_IMPERIAL_ARAMAIC` `int`  

`IntlChar::BLOCK_CODE_OLD_SOUTH_ARABIAN` `int`  

`IntlChar::BLOCK_CODE_AVESTAN` `int`  

`IntlChar::BLOCK_CODE_INSCRIPTIONAL_PARTHIAN` `int`  

`IntlChar::BLOCK_CODE_INSCRIPTIONAL_PAHLAVI` `int`  

`IntlChar::BLOCK_CODE_OLD_TURKIC` `int`  

`IntlChar::BLOCK_CODE_RUMI_NUMERAL_SYMBOLS` `int`  

`IntlChar::BLOCK_CODE_KAITHI` `int`  

`IntlChar::BLOCK_CODE_EGYPTIAN_HIEROGLYPHS` `int`  

`IntlChar::BLOCK_CODE_ENCLOSED_ALPHANUMERIC_SUPPLEMENT` `int`  

`IntlChar::BLOCK_CODE_ENCLOSED_IDEOGRAPHIC_SUPPLEMENT` `int`  

`IntlChar::BLOCK_CODE_CJK_UNIFIED_IDEOGRAPHS_EXTENSION_C` `int`  

`IntlChar::BLOCK_CODE_MANDAIC` `int`  

`IntlChar::BLOCK_CODE_BATAK` `int`  

`IntlChar::BLOCK_CODE_ETHIOPIC_EXTENDED_A` `int`  

`IntlChar::BLOCK_CODE_BRAHMI` `int`  

`IntlChar::BLOCK_CODE_BAMUM_SUPPLEMENT` `int`  

`IntlChar::BLOCK_CODE_KANA_SUPPLEMENT` `int`  

`IntlChar::BLOCK_CODE_PLAYING_CARDS` `int`  

`IntlChar::BLOCK_CODE_MISCELLANEOUS_SYMBOLS_AND_PICTOGRAPHS` `int`  

`IntlChar::BLOCK_CODE_EMOTICONS` `int`  

`IntlChar::BLOCK_CODE_TRANSPORT_AND_MAP_SYMBOLS` `int`  

`IntlChar::BLOCK_CODE_ALCHEMICAL_SYMBOLS` `int`  

`IntlChar::BLOCK_CODE_CJK_UNIFIED_IDEOGRAPHS_EXTENSION_D` `int`  

`IntlChar::BLOCK_CODE_ARABIC_EXTENDED_A` `int`  

`IntlChar::BLOCK_CODE_ARABIC_MATHEMATICAL_ALPHABETIC_SYMBOLS` `int`  

`IntlChar::BLOCK_CODE_CHAKMA` `int`  

`IntlChar::BLOCK_CODE_MEETEI_MAYEK_EXTENSIONS` `int`  

`IntlChar::BLOCK_CODE_MEROITIC_CURSIVE` `int`  

`IntlChar::BLOCK_CODE_MEROITIC_HIEROGLYPHS` `int`  

`IntlChar::BLOCK_CODE_MIAO` `int`  

`IntlChar::BLOCK_CODE_SHARADA` `int`  

`IntlChar::BLOCK_CODE_SORA_SOMPENG` `int`  

`IntlChar::BLOCK_CODE_SUNDANESE_SUPPLEMENT` `int`  

`IntlChar::BLOCK_CODE_TAKRI` `int`  

`IntlChar::BLOCK_CODE_BASSA_VAH` `int`  

`IntlChar::BLOCK_CODE_CAUCASIAN_ALBANIAN` `int`  

`IntlChar::BLOCK_CODE_COPTIC_EPACT_NUMBERS` `int`  

`IntlChar::BLOCK_CODE_COMBINING_DIACRITICAL_MARKS_EXTENDED` `int`  

`IntlChar::BLOCK_CODE_DUPLOYAN` `int`  

`IntlChar::BLOCK_CODE_ELBASAN` `int`  

`IntlChar::BLOCK_CODE_GEOMETRIC_SHAPES_EXTENDED` `int`  

`IntlChar::BLOCK_CODE_GRANTHA` `int`  

`IntlChar::BLOCK_CODE_KHOJKI` `int`  

`IntlChar::BLOCK_CODE_KHUDAWADI` `int`  

`IntlChar::BLOCK_CODE_LATIN_EXTENDED_E` `int`  

`IntlChar::BLOCK_CODE_LINEAR_A` `int`  

`IntlChar::BLOCK_CODE_MAHAJANI` `int`  

`IntlChar::BLOCK_CODE_MANICHAEAN` `int`  

`IntlChar::BLOCK_CODE_MENDE_KIKAKUI` `int`  

`IntlChar::BLOCK_CODE_MODI` `int`  

`IntlChar::BLOCK_CODE_MRO` `int`  

`IntlChar::BLOCK_CODE_MYANMAR_EXTENDED_B` `int`  

`IntlChar::BLOCK_CODE_NABATAEAN` `int`  

`IntlChar::BLOCK_CODE_OLD_NORTH_ARABIAN` `int`  

`IntlChar::BLOCK_CODE_OLD_PERMIC` `int`  

`IntlChar::BLOCK_CODE_ORNAMENTAL_DINGBATS` `int`  

`IntlChar::BLOCK_CODE_PAHAWH_HMONG` `int`  

`IntlChar::BLOCK_CODE_PALMYRENE` `int`  

`IntlChar::BLOCK_CODE_PAU_CIN_HAU` `int`  

`IntlChar::BLOCK_CODE_PSALTER_PAHLAVI` `int`  

`IntlChar::BLOCK_CODE_SHORTHAND_FORMAT_CONTROLS` `int`  

`IntlChar::BLOCK_CODE_SIDDHAM` `int`  

`IntlChar::BLOCK_CODE_SINHALA_ARCHAIC_NUMBERS` `int`  

`IntlChar::BLOCK_CODE_SUPPLEMENTAL_ARROWS_C` `int`  

`IntlChar::BLOCK_CODE_TIRHUTA` `int`  

`IntlChar::BLOCK_CODE_WARANG_CITI` `int`  

`IntlChar::BLOCK_CODE_COUNT` `int`  

`IntlChar::BLOCK_CODE_INVALID_CODE` `int`  

`IntlChar::BPT_NONE` `int`  

`IntlChar::BPT_OPEN` `int`  

`IntlChar::BPT_CLOSE` `int`  

`IntlChar::BPT_COUNT` `int`  

`IntlChar::EA_NEUTRAL` `int`  

`IntlChar::EA_AMBIGUOUS` `int`  

`IntlChar::EA_HALFWIDTH` `int`  

`IntlChar::EA_FULLWIDTH` `int`  

`IntlChar::EA_NARROW` `int`  

`IntlChar::EA_WIDE` `int`  

`IntlChar::EA_COUNT` `int`  

`IntlChar::UNICODE_CHAR_NAME` `int`  

`IntlChar::UNICODE_10_CHAR_NAME` `int`  

`IntlChar::EXTENDED_CHAR_NAME` `int`  

`IntlChar::CHAR_NAME_ALIAS` `int`  

`IntlChar::CHAR_NAME_CHOICE_COUNT` `int`  

`IntlChar::SHORT_PROPERTY_NAME` `int`  

`IntlChar::LONG_PROPERTY_NAME` `int`  

`IntlChar::PROPERTY_NAME_CHOICE_COUNT` `int`  

`IntlChar::DT_NONE` `int`  

`IntlChar::DT_CANONICAL` `int`  

`IntlChar::DT_COMPAT` `int`  

`IntlChar::DT_CIRCLE` `int`  

`IntlChar::DT_FINAL` `int`  

`IntlChar::DT_FONT` `int`  

`IntlChar::DT_FRACTION` `int`  

`IntlChar::DT_INITIAL` `int`  

`IntlChar::DT_ISOLATED` `int`  

`IntlChar::DT_MEDIAL` `int`  

`IntlChar::DT_NARROW` `int`  

`IntlChar::DT_NOBREAK` `int`  

`IntlChar::DT_SMALL` `int`  

`IntlChar::DT_SQUARE` `int`  

`IntlChar::DT_SUB` `int`  

`IntlChar::DT_SUPER` `int`  

`IntlChar::DT_VERTICAL` `int`  

`IntlChar::DT_WIDE` `int`  

`IntlChar::DT_COUNT` `int`  

`IntlChar::JT_NON_JOINING` `int`  

`IntlChar::JT_JOIN_CAUSING` `int`  

`IntlChar::JT_DUAL_JOINING` `int`  

`IntlChar::JT_LEFT_JOINING` `int`  

`IntlChar::JT_RIGHT_JOINING` `int`  

`IntlChar::JT_TRANSPARENT` `int`  

`IntlChar::JT_COUNT` `int`  

`IntlChar::JG_NO_JOINING_GROUP` `int`  

`IntlChar::JG_AIN` `int`  

`IntlChar::JG_ALAPH` `int`  

`IntlChar::JG_ALEF` `int`  

`IntlChar::JG_BEH` `int`  

`IntlChar::JG_BETH` `int`  

`IntlChar::JG_DAL` `int`  

`IntlChar::JG_DALATH_RISH` `int`  

`IntlChar::JG_E` `int`  

`IntlChar::JG_FEH` `int`  

`IntlChar::JG_FINAL_SEMKATH` `int`  

`IntlChar::JG_GAF` `int`  

`IntlChar::JG_GAMAL` `int`  

`IntlChar::JG_HAH` `int`  

`IntlChar::JG_TEH_MARBUTA_GOAL` `int`  

`IntlChar::JG_HAMZA_ON_HEH_GOAL` `int`  

`IntlChar::JG_HE` `int`  

`IntlChar::JG_HEH` `int`  

`IntlChar::JG_HEH_GOAL` `int`  

`IntlChar::JG_HETH` `int`  

`IntlChar::JG_KAF` `int`  

`IntlChar::JG_KAPH` `int`  

`IntlChar::JG_KNOTTED_HEH` `int`  

`IntlChar::JG_LAM` `int`  

`IntlChar::JG_LAMADH` `int`  

`IntlChar::JG_MEEM` `int`  

`IntlChar::JG_MIM` `int`  

`IntlChar::JG_NOON` `int`  

`IntlChar::JG_NUN` `int`  

`IntlChar::JG_PE` `int`  

`IntlChar::JG_QAF` `int`  

`IntlChar::JG_QAPH` `int`  

`IntlChar::JG_REH` `int`  

`IntlChar::JG_REVERSED_PE` `int`  

`IntlChar::JG_SAD` `int`  

`IntlChar::JG_SADHE` `int`  

`IntlChar::JG_SEEN` `int`  

`IntlChar::JG_SEMKATH` `int`  

`IntlChar::JG_SHIN` `int`  

`IntlChar::JG_SWASH_KAF` `int`  

`IntlChar::JG_SYRIAC_WAW` `int`  

`IntlChar::JG_TAH` `int`  

`IntlChar::JG_TAW` `int`  

`IntlChar::JG_TEH_MARBUTA` `int`  

`IntlChar::JG_TETH` `int`  

`IntlChar::JG_WAW` `int`  

`IntlChar::JG_YEH` `int`  

`IntlChar::JG_YEH_BARREE` `int`  

`IntlChar::JG_YEH_WITH_TAIL` `int`  

`IntlChar::JG_YUDH` `int`  

`IntlChar::JG_YUDH_HE` `int`  

`IntlChar::JG_ZAIN` `int`  

`IntlChar::JG_FE` `int`  

`IntlChar::JG_KHAPH` `int`  

`IntlChar::JG_ZHAIN` `int`  

`IntlChar::JG_BURUSHASKI_YEH_BARREE` `int`  

`IntlChar::JG_FARSI_YEH` `int`  

`IntlChar::JG_NYA` `int`  

`IntlChar::JG_ROHINGYA_YEH` `int`  

`IntlChar::JG_MANICHAEAN_ALEPH` `int`  

`IntlChar::JG_MANICHAEAN_AYIN` `int`  

`IntlChar::JG_MANICHAEAN_BETH` `int`  

`IntlChar::JG_MANICHAEAN_DALETH` `int`  

`IntlChar::JG_MANICHAEAN_DHAMEDH` `int`  

`IntlChar::JG_MANICHAEAN_FIVE` `int`  

`IntlChar::JG_MANICHAEAN_GIMEL` `int`  

`IntlChar::JG_MANICHAEAN_HETH` `int`  

`IntlChar::JG_MANICHAEAN_HUNDRED` `int`  

`IntlChar::JG_MANICHAEAN_KAPH` `int`  

`IntlChar::JG_MANICHAEAN_LAMEDH` `int`  

`IntlChar::JG_MANICHAEAN_MEM` `int`  

`IntlChar::JG_MANICHAEAN_NUN` `int`  

`IntlChar::JG_MANICHAEAN_ONE` `int`  

`IntlChar::JG_MANICHAEAN_PE` `int`  

`IntlChar::JG_MANICHAEAN_QOPH` `int`  

`IntlChar::JG_MANICHAEAN_RESH` `int`  

`IntlChar::JG_MANICHAEAN_SADHE` `int`  

`IntlChar::JG_MANICHAEAN_SAMEKH` `int`  

`IntlChar::JG_MANICHAEAN_TAW` `int`  

`IntlChar::JG_MANICHAEAN_TEN` `int`  

`IntlChar::JG_MANICHAEAN_TETH` `int`  

`IntlChar::JG_MANICHAEAN_THAMEDH` `int`  

`IntlChar::JG_MANICHAEAN_TWENTY` `int`  

`IntlChar::JG_MANICHAEAN_WAW` `int`  

`IntlChar::JG_MANICHAEAN_YODH` `int`  

`IntlChar::JG_MANICHAEAN_ZAYIN` `int`  

`IntlChar::JG_STRAIGHT_WAW` `int`  

`IntlChar::JG_COUNT` `int`  

`IntlChar::GCB_OTHER` `int`  

`IntlChar::GCB_CONTROL` `int`  

`IntlChar::GCB_CR` `int`  

`IntlChar::GCB_EXTEND` `int`  

`IntlChar::GCB_L` `int`  

`IntlChar::GCB_LF` `int`  

`IntlChar::GCB_LV` `int`  

`IntlChar::GCB_LVT` `int`  

`IntlChar::GCB_T` `int`  

`IntlChar::GCB_V` `int`  

`IntlChar::GCB_SPACING_MARK` `int`  

`IntlChar::GCB_PREPEND` `int`  

`IntlChar::GCB_REGIONAL_INDICATOR` `int`  

`IntlChar::GCB_COUNT` `int`  

`IntlChar::WB_OTHER` `int`  

`IntlChar::WB_ALETTER` `int`  

`IntlChar::WB_FORMAT` `int`  

`IntlChar::WB_KATAKANA` `int`  

`IntlChar::WB_MIDLETTER` `int`  

`IntlChar::WB_MIDNUM` `int`  

`IntlChar::WB_NUMERIC` `int`  

`IntlChar::WB_EXTENDNUMLET` `int`  

`IntlChar::WB_CR` `int`  

`IntlChar::WB_EXTEND` `int`  

`IntlChar::WB_LF` `int`  

`IntlChar::WB_MIDNUMLET` `int`  

`IntlChar::WB_NEWLINE` `int`  

`IntlChar::WB_REGIONAL_INDICATOR` `int`  

`IntlChar::WB_HEBREW_LETTER` `int`  

`IntlChar::WB_SINGLE_QUOTE` `int`  

`IntlChar::WB_DOUBLE_QUOTE` `int`  

`IntlChar::WB_COUNT` `int`  

`IntlChar::SB_OTHER` `int`  

`IntlChar::SB_ATERM` `int`  

`IntlChar::SB_CLOSE` `int`  

`IntlChar::SB_FORMAT` `int`  

`IntlChar::SB_LOWER` `int`  

`IntlChar::SB_NUMERIC` `int`  

`IntlChar::SB_OLETTER` `int`  

`IntlChar::SB_SEP` `int`  

`IntlChar::SB_SP` `int`  

`IntlChar::SB_STERM` `int`  

`IntlChar::SB_UPPER` `int`  

`IntlChar::SB_CR` `int`  

`IntlChar::SB_EXTEND` `int`  

`IntlChar::SB_LF` `int`  

`IntlChar::SB_SCONTINUE` `int`  

`IntlChar::SB_COUNT` `int`  

`IntlChar::LB_UNKNOWN` `int`  

`IntlChar::LB_AMBIGUOUS` `int`  

`IntlChar::LB_ALPHABETIC` `int`  

`IntlChar::LB_BREAK_BOTH` `int`  

`IntlChar::LB_BREAK_AFTER` `int`  

`IntlChar::LB_BREAK_BEFORE` `int`  

`IntlChar::LB_MANDATORY_BREAK` `int`  

`IntlChar::LB_CONTINGENT_BREAK` `int`  

`IntlChar::LB_CLOSE_PUNCTUATION` `int`  

`IntlChar::LB_COMBINING_MARK` `int`  

`IntlChar::LB_CARRIAGE_RETURN` `int`  

`IntlChar::LB_EXCLAMATION` `int`  

`IntlChar::LB_GLUE` `int`  

`IntlChar::LB_HYPHEN` `int`  

`IntlChar::LB_IDEOGRAPHIC` `int`  

`IntlChar::LB_INSEPARABLE` `int`  

`IntlChar::LB_INSEPERABLE` `int`  

`IntlChar::LB_INFIX_NUMERIC` `int`  

`IntlChar::LB_LINE_FEED` `int`  

`IntlChar::LB_NONSTARTER` `int`  

`IntlChar::LB_NUMERIC` `int`  

`IntlChar::LB_OPEN_PUNCTUATION` `int`  

`IntlChar::LB_POSTFIX_NUMERIC` `int`  

`IntlChar::LB_PREFIX_NUMERIC` `int`  

`IntlChar::LB_QUOTATION` `int`  

`IntlChar::LB_COMPLEX_CONTEXT` `int`  

`IntlChar::LB_SURROGATE` `int`  

`IntlChar::LB_SPACE` `int`  

`IntlChar::LB_BREAK_SYMBOLS` `int`  

`IntlChar::LB_ZWSPACE` `int`  

`IntlChar::LB_NEXT_LINE` `int`  

`IntlChar::LB_WORD_JOINER` `int`  

`IntlChar::LB_H2` `int`  

`IntlChar::LB_H3` `int`  

`IntlChar::LB_JL` `int`  

`IntlChar::LB_JT` `int`  

`IntlChar::LB_JV` `int`  

`IntlChar::LB_CLOSE_PARENTHESIS` `int`  

`IntlChar::LB_CONDITIONAL_JAPANESE_STARTER` `int`  

`IntlChar::LB_HEBREW_LETTER` `int`  

`IntlChar::LB_REGIONAL_INDICATOR` `int`  

`IntlChar::LB_COUNT` `int`  

`IntlChar::NT_NONE` `int`  

`IntlChar::NT_DECIMAL` `int`  

`IntlChar::NT_DIGIT` `int`  

`IntlChar::NT_NUMERIC` `int`  

`IntlChar::NT_COUNT` `int`  

`IntlChar::HST_NOT_APPLICABLE` `int`  

`IntlChar::HST_LEADING_JAMO` `int`  

`IntlChar::HST_VOWEL_JAMO` `int`  

`IntlChar::HST_TRAILING_JAMO` `int`  

`IntlChar::HST_LV_SYLLABLE` `int`  

`IntlChar::HST_LVT_SYLLABLE` `int`  

`IntlChar::HST_COUNT` `int`  

`IntlChar::FOLD_CASE_DEFAULT` `int`  

`IntlChar::FOLD_CASE_EXCLUDE_SPECIAL_I` `int`  

</div>

# Changelog

| Version | Description |
|----|----|
| 8.4.0 | Added `IntlChar::PROPERTY_IDS_UNARY_OPERATOR`, `IntlChar::PROPERTY_ID_COMPAT_MATH_START`, `IntlChar::PROPERTY_ID_COMPAT_MATH_CONTINUE`. |
| 8.4.0 | The class constants are now typed. |
| 7.0.6 | The `IntlChar::NO_NUMERIC_VALUE` constant was added. |
