import { Component } from '@angular/core';
import { CurrencyService } from './currency.service';

@Component({
  selector: 'app-root',
  templateUrl: './app.component.html',
  styleUrls: ['./app.component.css']
})
export class AppComponent {
  selectedDate: string = '';
  rates: any[] = [];
  filteredRates: any[] = [];
  message: string = '';

  // Filtry
  filterYear: string = '';
  filterQuarter: string = '';
  filterMonth: string = '';

  constructor(private currencyService: CurrencyService) {}

  fetchData() {
    if (!this.selectedDate) {
      this.message = 'Wybierz datę!';
      return;
    }
    this.message = 'Pobieranie...';
    this.currencyService.fetchFromNbp(this.selectedDate).subscribe({
      next: (res) => {
        this.message = res.message;
        this.loadRates();
      },
      error: (err) => this.message = 'Błąd pobierania danych (może to weekend?).'
    });
  }

  loadRates() {
    this.currencyService.getRatesByDate(this.selectedDate).subscribe(data => {
      this.rates = data.map(r => {
        const d = new Date(r.date);
        const month = d.getMonth() + 1;
        return {
          ...r,
          year: d.getFullYear().toString(),
          month: month.toString().padStart(2, '0'),
          quarter: Math.ceil(month / 3).toString()
        };
      });
      this.applyFilters();
    });
  }

  applyFilters() {
    this.filteredRates = this.rates.filter(r => {
      const matchYear = this.filterYear ? r.year === this.filterYear : true;
      const matchQuarter = this.filterQuarter ? r.quarter === this.filterQuarter : true;
      const matchMonth = this.filterMonth ? r.month === this.filterMonth : true;
      return matchYear && matchQuarter && matchMonth;
    });
  }
}