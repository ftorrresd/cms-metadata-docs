document$.subscribe(function() {
  var tables = document.querySelectorAll("article table:not([class])");
  tables.forEach(function(table) {
    // Skip if table is inside a .no-filter div
    if (table.closest("div.no-filter") !== null) return;

    var tf = new TableFilter(table, {
      base_path: 'https://unpkg.com/tablefilter@0.7.3/dist/tablefilter/',
      responsive: true,
      filters_row_index: 1,
      highlight_keywords: true,
      alternate_rows: true,
      auto_filter: true,
      auto_filter_delay: 100, // reduced delay for more immediate filtering
      extensions: [{
        name: 'sort'
      }],
      col_types: 'string',
      themes: [{
        name: 'transparent'
      }]
    });
    tf.init();
  });
});
