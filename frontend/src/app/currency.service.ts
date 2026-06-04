import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

@Injectable({ providedIn: 'root' })
export class CurrencyService {
  private apiUrl = 'http://localhost:8000/currencies';

  constructor(private http: HttpClient) {}

  fetchFromNbp(date: string): Observable<any> {
    return this.http.post(`${this.apiUrl}/fetch?date_str=${date}`, {});
  }

  getRatesByDate(date: string): Observable<any[]> {
    return this.http.get<any[]>(`${this.apiUrl}/${date}`);
  }
}