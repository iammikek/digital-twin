<!-- Source: PHP Documentation, php/doc-en, reference/stream/php_user_filter/onclose.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

php_user_filter::onClose

Called when closing the filter

# Description

    void php_user_filter::onClose()

This method is called upon filter shutdown (typically, this is also during stream shutdown), and is executed *after* the `flush` method is called. If any resources were allocated or initialized during `onCreate()` this would be the time to destroy or dispose of them.

# Parameters

# Return Values

Return value is ignored.
