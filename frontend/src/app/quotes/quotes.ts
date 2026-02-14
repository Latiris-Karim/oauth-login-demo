import { Component, signal } from '@angular/core';
import { HttprequestService } from '../services/http.service';

@Component({
  standalone: true,
  selector: 'app-quotes',
  templateUrl: './quotes.html'
})
export class QuotesComponent {
  quotes = signal<any[]>([]);//auto detect changes and updates dom

  constructor(private http: HttprequestService) {
    this.http.get('quotes').subscribe(data => {
      this.quotes.set(data);
    });
  }
}
