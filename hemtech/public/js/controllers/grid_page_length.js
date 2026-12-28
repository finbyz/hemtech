// Show up to this many rows on one page in every child table: forms, dialogs and prompts.
// Frappe takes the page size from each child DocType ("Grid Page Length", 50 by default) and
// uses 50 for dialog tables that have no DocType, so it cannot be set in one place.
// Every row on the page is drawn, so lower this number if large documents become slow.
const GRID_PAGE_LENGTH = 50000;

function raise_page_length(grid) {
	const setup_grid_pagination = grid.setup_grid_pagination;

	grid.setup_grid_pagination = function () {
		setup_grid_pagination.apply(this, arguments);

		const pagination = this.grid_pagination;
		if (pagination.page_length >= GRID_PAGE_LENGTH) return;

		pagination.page_length = GRID_PAGE_LENGTH;
		pagination.total_pages = Math.ceil(this.data.length / GRID_PAGE_LENGTH);
		pagination.render_pagination();
	};
}

// Patch the prototype, so classes that already extend ControlTable are covered too.
const table_control = frappe.ui.form.ControlTable.prototype;
const make_table = table_control.make;

table_control.make = function () {
	make_table.apply(this, arguments);
	// the grid sets up its pagination later, on its first refresh
	raise_page_length(this.grid);
};
