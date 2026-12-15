<?php
/**
 * WPCode PHP snippet "Audit Fixes (Dec 15)" – Run Everywhere.
 * 1. Unique form field IDs when a page has more than one Elementor form (A1 in the Dec 15 audit).
 * 2. Self-referencing canonical on paginated static pages such as /insights/page/2/ (B2).
 * 3. 301 posts requested at the site root (/slug/) to their /insights/slug/ permalink (B4).
 * 4. Open Graph locale en_AU instead of en_US (B3).
 */

/* 1. Elementor renders id="form-field-<custom_id>" for every form, so two forms on one page repeat IDs and the
      lower form's labels operate the upper form. Add the widget ID as a suffix to id / for / aria-describedby.
      Field names (form_fields[...]), emails and tracking are unchanged. A small JS helper (Custom Code
      "Form ID helper") keeps Elementor's server-side error messages attached to the right field. */
add_filter( 'elementor/widget/render_content', function ( $content, $widget ) {
	if ( 'form' !== $widget->get_name() ) {
		return $content;
	}
	$suffix = '-' . $widget->get_id();
	return preg_replace(
		'/\b(id|for|aria-describedby)="(form-field-[A-Za-z0-9_-]+)"/',
		'$1="$2' . $suffix . '"',
		$content
	);
}, 10, 2 );

/* 2. Paginated static pages (Elementor loop grids, e.g. /insights/page/2/) canonicalise to themselves. */
add_filter( 'rank_math/frontend/canonical', function ( $canonical ) {
	if ( is_page() ) {
		$paged = max( (int) get_query_var( 'paged' ), (int) get_query_var( 'page' ) );
		if ( $paged > 1 ) {
			return trailingslashit( get_permalink() ) . 'page/' . $paged . '/';
		}
	}
	return $canonical;
} );

/* 3. A post requested outside /insights/ (e.g. an old dev or blog URL at the root) redirects to its permalink. */
add_action( 'template_redirect', function () {
	if ( ! is_singular( 'post' ) || is_preview() || is_feed() ) {
		return;
	}
	$path      = wp_parse_url( $_SERVER['REQUEST_URI'], PHP_URL_PATH );
	$permalink = get_permalink();
	$target = trailingslashit( (string) wp_parse_url( $permalink, PHP_URL_PATH ) );
	if ( $path && $permalink && 0 !== strpos( trailingslashit( $path ), $target ) ) {
		$query = wp_parse_url( $_SERVER['REQUEST_URI'], PHP_URL_QUERY );
		wp_safe_redirect( $permalink . ( $query ? '?' . $query : '' ), 301 );
		exit;
	}
}, 1 );

/* 4. Open Graph locale for an Australian site. */
add_filter( 'rank_math/opengraph/facebook/og_locale', function () {
	return 'en_AU';
} );
